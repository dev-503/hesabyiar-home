# حساب‌یار و پیمان — صفحه‌های معرفی

- `/` حساب‌یار (حسابداری تولیدی و بازرگانی)
- `/payman` پیمان (مدیریت اقساط)
- `/mobile` حسابداری موبایل پیمان

سایت کاملاً ایستا است؛ فرم، پایگاه داده و رمز ندارد.

## انتشار روی Cloudflare (یکی از این راه‌ها)

- **Workers متصل به گیت‌هاب:** Create application → اتصال مخزن گیت‌هاب → همین مخزن. تنظیمات از `wrangler.jsonc` خوانده می‌شود (Deploy command: `npx wrangler deploy`). نام Worker باید با `name` در همان فایل یکی باشد.
- **Pages متصل به گیت‌هاب:** Framework preset: None · Build command: خالی · Output directory: `dist`
- **دستی:** محتوای `worker.js` را در Edit code جای‌گذاری کنید.

## ویرایش
| چه چیزی | کجا |
|---|---|
| متن حساب‌یار | `src/page.html` |
| متن پیمان | `src/payman.html` |
| متن حسابداری موبایل | `src/mobile.html` و `src/mobile.css` |
| قابلیت‌ها و پرسش‌ها | `src/content.py` |
| ظاهر | `src/site.css` و `src/payman.css` |
| رفتار صفحه | `dist/assets/app.js` و `dist/assets/payman.js` |

فایل‌های HTML و CSS داخل `dist` و فایل `worker.js` خروجی ساخت‌اند. پس از ویرایش:

```bash
git clone https://github.com/Sepantapouya/kashi ../kashi
(cd ../kashi/packages/tokens && node build.mjs)
KASHI=$PWD/../kashi python3 src/build.py
python3 src/single.py
```

مجوزهای کاشی، آیکون‌ها و فونت وزیرمتن در `dist/assets` قرار دارند.
