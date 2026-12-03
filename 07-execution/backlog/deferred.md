# Non-Must scope register

[RTM](../../02-mvp/requirements-traceability.html). Should = candidate after capacity/decision review, Could = optional, Won't = explicitly outside MVP. Unscheduled and unestimated; promotion requires Product Owner and revised estimate.

| FR | Priority | Title | Source acceptance |
| --- | --- | --- | --- |
| M01-FR-25 | S | SAML | اتصال به IdP با استاندارد SAML در صورت نیاز مشتری. |
| M01-FR-26 | S | FIDO2 / WebAuthn | پشتیبانی روش مقاوم‌تر در برابر فیشینگ پس از ارزیابی. |
| M01-FR-27 | S | چند IdP | اتصال و اداره هم‌زمان چند صادرکننده در سناریوی مورد توافق. |
| M01-FR-28 | S | بازبینی دسترسی | بررسی دوره‌ای تخصیص نقش و دسترسی توسط مالک مسئول. |
| M02-FR-09 | S | Automatic Resource Discovery | کشف فقط در دامنه مجاز؛ تأیید پیش از انتشار. |
| M02-FR-16 | S | Connector High Availability | مسیر افزونه و Failover پس از اعتبارسنجی. |
| M02-FR-17 | S | Advanced Multi-site Routing | مسیریابی پیچیده بین Siteها طبق طراحی آینده. |
| M02-FR-27 | S | Private UDP Access | پشتیبانی UDP خصوصی منتخب پس از آزمون. |
| M02-FR-28 | W | CIDR / Full Subnet Access | اعطای کل محدوده IP؛ خارج MVP. |
| M02-FR-29 | W | Internet Exit Node | عبور اینترنت عمومی از گره خروج؛ خارج MVP. |
| M02-FR-30 | W | Full VPN Replacement | حذف کامل VPN پیش از اعتبارسنجی همه نیازها؛ خارج MVP. |
| M02-FR-38 | S | Device Approval | تأیید مدیر برای ثبت دستگاه در سیاست‌های لازم. |
| M02-FR-39 | W | Advanced Device Posture | بررسی پیشرفته سلامت میزبان؛ خارج MVP. |
| M02-FR-40 | W | EDR / MDM Integration | اتصال ابزارهای امنیت و مدیریت دستگاه؛ خارج MVP. |
| M02-FR-41 | W | Adaptive Access Policies | تغییر تصمیم خودکار بر اساس ریسک پویا؛ خارج MVP. |
| M02-FR-51 | S | Machine Client Access | دسترسی Client ماشین با هویت محدود و سیاست مستقل. |
| M02-FR-52 | C | Advanced Network Analytics | تحلیل پیشرفته ترافیک؛ اختیاری پس از MVP پایه. |
| M03-FR-09 | S | Request Templates | الگوی درخواست برای موارد تکراری بدون دورزدن اعتبارسنجی. |
| M03-FR-10 | S | Request Attachments | پیوست کنترل‌شده با سیاست نوع/دسترسی/نگهداری. |
| M03-FR-11 | C | Bulk Access Requests | درخواست گروهی با کنترل مستقل هر منبع؛ اختیاری. |
| M03-FR-22 | S | Parallel Approval | تأیید موازی؛ جزئیات quorum و تعارض بعداً. |
| M03-FR-23 | S | Approver Delegation | تفویض موقت و محدود با ثبت عامل اصلی و عامل تصمیم. |
| M03-FR-24 | S | Approval Escalation | ارجاع در تأخیر طبق سیاست بدون دورزدن مرحله لازم. |
| M03-FR-25 | W | Visual BPMN Workflow Designer | طراح بصری عمومی گردش‌کار؛ خارج MVP. |
| M03-FR-35 | S | First-use Activation | شروع اعتبار با اولین استفاده در محدوده سیاست؛ Should. |
| M03-FR-36 | S | Recurring Access Schedule | بازه‌های تکرارشونده محدود و بازبینی‌شده؛ Should. |
| M03-FR-37 | W | Dynamic Target Account Creation | ساخت حساب مقصد پویا؛ خارج MVP. |
| M03-FR-44 | S | External Ticketing Connector | اتصال واقعی به ITSM منتخب؛ Should. |
| M03-FR-45 | S | Ticket Status Synchronization | تطبیق وضعیت تیکت و درخواست بدون یکی‌انگاری مجوز. |
| M03-FR-46 | C | Chat Platform Notifications | اعلان پیام‌رسان؛ اختیاری. |
| M03-FR-47 | C | SMS Notification | اعلان پیامک؛ اختیاری. |
| M03-FR-48 | W | Full ITSM Platform | ساخت پلتفرم کامل مدیریت خدمات؛ خارج MVP. |
| M03-FR-60 | S | Workflow Analytics | تحلیل زمان رسیدگی و گلوگاه‌ها؛ Should. |
| M03-FR-61 | W | AI-based Automatic Approval | اعطای خودکار بر اساس تصمیم AI؛ خارج MVP. |
| M04-FR-05 | S | Read-only Automatic Discovery | خواندن حساب‌های موجود در مقصدهای پشتیبانی‌شده با هویت محدود؛ پیشنهاد ثبت و عدم تغییر مقصد. |
| M04-FR-10 | S | Automatic Classification Suggestion | پیشنهاد قابل بازبینی از اطلاعات کشف‌شده؛ عدم تغییر قطعی نوع یا اختیار بدون فرایند معتبر. |
| M04-FR-14 | S | Periodic Ownership Review | بازبینی مالکیت و پیگیری موارد بی‌پاسخ طبق سیاست. |
| M04-FR-17 | S | Dependency Discovery | کمک خواندنی به شناسایی وابستگی؛ نبود نتیجه کشف اثبات نبود وابستگی نیست. |
| M04-FR-21 | S | Periodic Account Review | بازبینی چرخه، وضعیت و ضرورت ادامه مدیریت. |
| M04-FR-25 | S | Access Certification | بازبینی و تأیید دوره‌ای مجوزهای حساب توسط مالک مجاز؛ خارج از الزامات Must. |
| M04-FR-29 | S | Account Risk Analysis | تحلیل ریسک قابل توضیح برای بازبینی انسانی؛ جایگزین Approval نیست. |
| M04-FR-31 | S | CMDB Integration | تطبیق اختیاری حساب/منبع با داده پیکربندی سازمان؛ کنترل تعارض و مرجع مالکیت. |
| M05-FR-05 | S | KMS / HSM Integration | بررسی اتصال زیرساخت مدیریت/حفاظت کلید در Should؛ قابلیت و لایسنس نیازمند آزمون. |
| M05-FR-09 | S | Advanced Checkout | سیاست‌های پیشرفته تخصیص و مدیریت رقابت؛ Should، نه تعهد MVP پایه. |
| M05-FR-13 | S | Additional Rotation Adapters | افزایش پوشش مقصد پس از ارزیابی و آزمون؛ Should. |
| M05-FR-16 | S | Advanced Target Health | پایش پیشرفته سلامت و ریسک مقصد؛ Should. |
| M05-FR-19 | S | Broader Automated Reconciliation | خودکارسازی کنترل‌شده برای مقصدهای بیشتر پس از اثبات قابلیت؛ Should. |
| M05-FR-23 | S | Dynamic Credential Feasibility | فقط بررسی امکان‌پذیری Dynamic منتخب؛ عرضه Dynamic Credentials خارج MVP. |
| M05-FR-29 | S | Advanced Risk Controls | تحلیل ریسک تکمیلی و سیاست‌های پیشرفته پس از اعتبارسنجی؛ Should. |
| M05-FR-34 | S | Advanced Failover | پروفایل Failover پیشرفته پس از آزمون و تصمیم توپولوژی؛ Should. |
| M06-FR-03 | S | VNC Session | ارزیابی اتصال VNC تحت سیاست و ضبط؛ Should. |
| M06-FR-08 | S | Live Observation | مشاهده زنده با Permission و Audit؛ نیازمند PoC و کنترل حریم خصوصی. |
| M06-FR-12 | S | Native PAM Client | مسیر بومی کنترل‌شده ممتاز فقط پس از اثبات کنترل‌های معادل؛ Should/PoC. |
| M06-FR-15 | S | SSH Certificate Support | بررسی صدور و استفاده از گواهی SSH محدود؛ Should. |
| M06-FR-19 | S | Host Audit Integration | هم‌بستگی شواهد میزبان و نشست در صورت امکان؛ Should. |
| M06-FR-23 | S | File Inspection | بازرسی پیشرفته فایل در مسیر کنترل‌شده پس از ارزیابی؛ Should. |
| M06-FR-26 | S | Advanced JEA | کنترل سطح فرمان/عملیات منتخب در مقصدهای آزموده؛ Should، نه تعهد کنترل جامع فرمان. |
| M06-FR-28 | S | Session Collaboration | همکاری کنترل‌شده با هویت و اختیار مستقل در نشست؛ Should. |
| M06-FR-32 | S | Advanced Session Timeline | خط زمانی تحلیلی و هم‌بستگی پیشرفته پس از MVP؛ Should. |
| M07-FR-04 | S | Audit Analytics | تحلیل روندها و شاخص‌ها با ارجاع به داده؛ Should. |
| M07-FR-07 | S | Immutable / WORM Storage | بررسی قابلیت منع بازنویسی/حذف Storage و محدودیت‌های Recovery/Hold؛ Should. |
| M07-FR-13 | S | Full-text Search | جست‌وجوی متنی منتخب پس از تعیین داده قابل index و سیاست حریم خصوصی؛ Should، نه OCR ویدئو. |
| M07-FR-15 | S | Case Collaboration | همکاری و یادداشت چند کاربر با مجوز و تاریخچه؛ Should. |
| M07-FR-19 | S | Watermark | برچسب دیداری نسخه ارائه‌شده برای بازدارندگی و انتساب؛ Should، نه تضمین جلوگیری از کپی. |
| M07-FR-23 | S | Evidence Redaction | ساخت نسخه مشتق پوشانده‌شده با ارتباط به اصل و Scope؛ Should. |
| M07-FR-26 | S | SIEM Adapters | اتصال اختصاصی به SIEM منتخب پس از بررسی قرارداد و Scope؛ Should. |
| M07-FR-31 | S | Advanced Streaming | پردازش جریان پیشرفته و مقیاس‌پذیر بعد از اعتبارسنجی؛ Should. |
| M08-FR-08 | S | Dark / Light Theme | تم‌های دیداری قابل انتخاب پس از بررسی خوانایی و سازگاری؛ Should. |
| M08-FR-09 | S | Personalization | ترجیحات محدود نمایش و چیدمان بدون تغییر مجوز؛ Should. |
| M08-FR-10 | S | Branding | هویت بصری مشتری در محدوده White Label مصوب؛ Should. |
| M08-FR-15 | S | Report Builder | ساخت گزارش سفارشی با کنترل داده و مجوز؛ Should. |
| M08-FR-16 | S | Controlled Bulk Operations | عملیات چندشیئی با Preview، کنترل مستقل هر مورد و نتیجه جزئی؛ Should. |
| M09-FR-17 | S | ITSM Adapter | یکپارچه‌سازی منتخب ITSM پس از تصمیم؛ Should و بدون اعطای مستقل. |
| M09-FR-18 | S | SIEM-specific Adapter | اتصال اختصاصی به SIEM منتخب با قرارداد و Scope؛ Should. |
| M10-FR-04 | S | Kubernetes Package | بسته استقرار Kubernetes پس از انتخاب و آزمون؛ Should. |
| M10-FR-09 | S | Application Performance Monitoring | پایش پیشرفته عملکرد و Trace پس از تعیین امنیت و ظرفیت؛ Should. |
| M10-FR-14 | S | HSM Integration | ارزیابی حفاظت سخت‌افزاری کلید در Should؛ بدون الزام نسخه پایه. |
| M10-FR-18 | S | Disaster Recovery Site | سایت بازیابی جدا و آزموده در Should؛ DR automation جامع خارج MVP. |
| M10-FR-24 | S | Advanced Release Automation | خودکارسازی پیشرفته انتشار/ارتقا پس از ارزیابی؛ Should. |
| M10-FR-27 | S | Tested Enterprise HA | پروفایل HA با Failure Domain، Failover و ظرفیت آزموده؛ Should. |
| M10-FR-30 | S | Autoscaling | مقیاس‌پذیری خودکار پس از آزمون State/Worker و محدودیت‌ها؛ Should. |
| M10-FR-34 | S | Advanced Support Portal | پورتال پیشرفته پشتیبانی در Should، بدون اتصال بیرونی اجباری. |
| M10-FR-37 | S | Compliance Framework Mapping | نگاشت کنترل‌ها به چارچوب منتخب پس از تعیین دامنه؛ Should، نه گواهی انطباق. |
