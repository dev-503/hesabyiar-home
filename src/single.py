# python3 src/single.py → worker.js : کل سایت در یک فایل برای ویرایشگر داشبورد Workers
import base64, json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
dist = root / "dist"
TYPES = {"html":"text/html; charset=utf-8","css":"text/css; charset=utf-8","js":"text/javascript; charset=utf-8","txt":"text/plain; charset=utf-8","md":"text/plain; charset=utf-8","webp":"image/webp","png":"image/png","jpg":"image/jpeg","svg":"image/svg+xml","woff2":"font/woff2"}
rows = []
for f in sorted(dist.rglob("*")):
    if not f.is_file() or f.name == "_headers": continue
    path = "/" + f.relative_to(dist).as_posix(); ext = f.suffix[1:]
    text = TYPES[ext].startswith("text/")
    if text:
        body = json.dumps(f.read_text(), ensure_ascii=False).replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    else:
        b = base64.b64encode(f.read_bytes()).decode()
        body = "[\n" + ",\n".join(json.dumps(b[i:i+4000]) for i in range(0, len(b), 4000)) + "\n].join('')"
    rows.append(f"{json.dumps(path)}: [{json.dumps(TYPES[ext])}, {0 if text else 1}, {body}]")
headers = dict(l.strip().split(": ", 1) for l in (dist / "_headers").read_text().split("\n\n")[0].splitlines()[1:])
code = r"""// حساب‌یار و پیمان: کل سایت در یک Cloudflare Worker (ساخته‌شده با src/single.py)
const SECURITY = __HEADERS__;
const cache = new Map();

export default {
  async fetch(request) {
    if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method not allowed", { status: 405, headers: SECURITY });
    const url = new URL(request.url);
    const path = url.pathname === "/" ? "/index.html" : /^\/payman\/?$/.test(url.pathname) ? "/payman.html" : /^\/mobile\/?$/.test(url.pathname) ? "/mobile.html" : url.pathname;
    if (!Object.hasOwn(FILES, path)) return new Response("صفحه پیدا نشد", { status: 404, headers: { "content-type": "text/plain; charset=utf-8", ...SECURITY } });
    const [type, binary, data] = FILES[path];
    let body = data;
    if (binary) {
      body = cache.get(path);
      if (!body) {
        const s = atob(data);
        body = new Uint8Array(s.length);
        for (let i = 0; i < s.length; i++) body[i] = s.charCodeAt(i);
        cache.set(path, body);
      }
    }
    const control = url.searchParams.has("v") || path.endsWith(".woff2") ? "public, max-age=31536000, immutable" : path.endsWith(".html") ? "no-cache" : "public, max-age=3600";
    return new Response(request.method === "HEAD" ? null : body, { headers: { "content-type": type, "cache-control": control, ...SECURITY } });
  },
};
""".replace("__HEADERS__", json.dumps(headers, indent=2))
(root / "worker.js").write_text(code + "\nconst FILES = {\n" + ",\n".join(rows) + "\n};\n")
print(len(rows), "files")
