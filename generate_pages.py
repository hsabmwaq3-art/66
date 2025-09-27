# UAE Car Service Website Page Generator
# This script generates hundreds of location and service-specific pages for SEO

import os
import json
from datetime import datetime

# UAE locations and areas
uae_locations = {
    'dubai': {
        'name': 'دبي',
        'areas': [
            'دبي مارينا', 'جميرا', 'البرشاء', 'ديرة', 'بر دبي', 'وسط المدينة',
            'الخليج التجاري', 'جميرا بيتش ريزيدنس', 'النخلة الجميرا', 'مدينة دبي للإنترنت',
            'مدينة دبي للإعلام', 'المدينة الأكاديمية', 'دبي لاند', 'المدينة الرياضية',
            'موتور سيتي', 'الينابيع', 'المروج', 'المدن', 'العين', 'مردف',
            'فستيفال سيتي', 'الخوانيج', 'المزهر', 'الورقاء', 'نخلة ديرة',
            'دبي الجنوب', 'المدينة العالمية', 'دبي لاند ريزيدنس', 'قرية الجميرا الدائرية',
            'جنوب الطوار', 'ندعة الحمرية', 'المنطقة الحرة بمطار دبي'
        ]
    },
    'abudhabi': {
        'name': 'أبوظبي',
        'areas': [
            'جزيرة الريم', 'الكورنيش', 'مدينة زايد', 'الخالدية', 'المرور', 'الظفرة',
            'جزيرة السعديات', 'جزيرة ياس', 'الوحدة', 'الزعفرانة', 'الشهامة',
            'الشمخة', 'المصفح', 'مدينة محمد بن زايد', 'العين الفايضة', 'أم النار',
            'الرحبة', 'مدينة خليفة', 'الزاهية', 'الرويس', 'مرفأ', 'الفاهدي',
            'التوام', 'ليوا', 'حفيت', 'المقام'
        ]
    },
    'sharjah': {
        'name': 'الشارقة',
        'areas': [
            'الرولة', 'النباعة', 'المجاز', 'القصباء', 'كلباء', 'خورفكان',
            'الذيد', 'دبا الحصن', 'النحيل', 'المنطقة الصناعية', 'الحليو',
            'البطائح', 'ملك', 'الطوية', 'حتا', 'المدام', 'الفقع',
            'غياثي', 'الطيار', 'الحمرية', 'المنتزه', 'الوحيدة'
        ]
    },
    'ajman': {
        'name': 'عجمان',
        'areas': [
            'النعيمية', 'الراشدية', 'الروضة', 'المنطقة الحرة', 'مصفوت', 'المنامة',
            'الجرف', 'الزوراء', 'الحميدية', 'النخيل', 'الصناعية', 'الروضة الثانية'
        ]
    },
    'fujairah': {
        'name': 'الفجيرة',
        'areas': [
            'الفجيرة المدينة', 'دبا الفجيرة', 'مربح', 'البثنة', 'الطيبة',
            'الحيل', 'الوحلة', 'الحلاة', 'القريا', 'الدقداقة', 'صقر'
        ]
    },
    'ras_al_khaimah': {
        'name': 'رأس الخيمة',
        'areas': [
            'النخيل', 'المعمورة', 'الحمرا', 'الجزيرة الحمراء', 'الجير',
            'منطقة الصناعات', 'مطار رأس الخيمة', 'شعم', 'الرمس', 'الدقداقة'
        ]
    },
    'umm_al_quwain': {
        'name': 'أم القيوين',
        'areas': [
            'أم القيوين المدينة', 'الراشد', 'السلامة', 'فلج المعلا',
            'السنية', 'الدر'
        ]
    }
}

# Service types
services = [
    'ونش', 'نقل السيارات', 'خدمات طوارئ', 'شاحنة مسطحة',
    'إصلاح إطارات', 'تشغيل البطارية', 'نفاد الوقود', 'فتح السيارة'
]

# Car types
car_types = [
    'سيدان', 'SUV', 'هاتشباك', 'كوبيه', 'سيارات فاخرة', 'شاحنات',
    'دراجات نارية', 'باصات', 'معدات ثقيلة'
]

def generate_page_content(emirate, area, service, car_type=''):
    emirate_name = uae_locations[emirate]['name']
    phone = "0561309910"
    
    title = f"{service} {area} - {emirate_name} | اتصل: {phone}"
    description = f"خدمات {service} متخصصة في {area}، {emirate_name}. متوفر 24/7 لجميع أنواع السيارات. اتصل الآن: {phone}"
    keywords = f"{service} {area}, {service} {emirate_name}, نقل السيارات {area}, خدمات طوارئ {area}, {phone}"
    
    if car_type:
        title = f"{service} {car_type} في {area} - {emirate_name}"
        description = f"خدمات {service} متخصصة لـ {car_type} في {area}، {emirate_name}. فريق مدرب وخدمة آمنة 24/7"
        keywords += f", {service} {car_type}, نقل {car_type} {area}"
    
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{description}">
    <meta name="keywords" content="{keywords}">
    <title>{title}</title>
    
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../styles.css">
</head>
<body>
    <!-- WhatsApp Floating Button -->
    <div class="whatsapp-float">
        <a href="https://wa.me/971561309910" target="_blank" title="تواصل معنا عبر واتساب">
            <i class="fab fa-whatsapp"></i>
        </a>
    </div>

    <!-- Phone Call Floating Button -->
    <div class="phone-float">
        <a href="tel:+971561309910" title="اتصل بنا الآن">
            <i class="fas fa-phone"></i>
        </a>
    </div>

    <!-- Header -->
    <header class="header">
        <div class="container">
            <div class="header-top">
                <div class="contact-info">
                    <span><i class="fas fa-phone"></i> {phone}</span>
                    <span><i class="fas fa-envelope"></i> info@uae-carservice.com</span>
                    <span><i class="fas fa-clock"></i> خدمة 24/7</span>
                </div>
            </div>
            
            <nav class="navbar">
                <div class="nav-container">
                    <div class="logo">
                        <h1><a href="../index.html"><i class="fas fa-truck"></i> خدمات نقل السيارات الإمارات</a></h1>
                    </div>
                    
                    <ul class="nav-menu">
                        <li><a href="../index.html" class="nav-link">الرئيسية</a></li>
                        <li><a href="tel:+971561309910" class="nav-link btn-primary">اتصل الآن</a></li>
                    </ul>
                </div>
            </nav>
        </div>
    </header>

    <!-- Hero Section -->
    <section class="hero">
        <div class="hero-content">
            <div class="container">
                <div class="hero-text">
                    <h1 class="hero-title">{service} في {area}</h1>
                    <p class="hero-subtitle">خدمات متخصصة في {emirate_name} • سريع وآمن ومضمون</p>
                    <div class="hero-buttons">
                        <a href="tel:+971561309910" class="btn btn-primary">
                            <i class="fas fa-phone"></i> اتصال فوري: {phone}
                        </a>
                        <a href="https://wa.me/971561309910" class="btn btn-secondary">
                            <i class="fab fa-whatsapp"></i> واتساب
                        </a>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Content Section -->
    <section class="services">
        <div class="container">
            <div class="section-header">
                <h2>{service} المتخصصة في {area}</h2>
                <p>نحن نقدم أفضل خدمات {service} في منطقة {area} بإمارة {emirate_name}</p>
            </div>
            
            <div class="services-grid">
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-truck"></i>
                    </div>
                    <h3>خدمة سريعة</h3>
                    <p>وصول خلال 15-30 دقيقة إلى موقعك في {area}</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-shield-alt"></i>
                    </div>
                    <h3>مؤمن بالكامل</h3>
                    <p>جميع خدماتنا مؤمنة ومضمونة في {emirate_name}</p>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-clock"></i>
                    </div>
                    <h3>متوفر 24/7</h3>
                    <p>خدمة على مدار الساعة في جميع أيام الأسبوع</p>
                </div>
            </div>

            <div class="section-header" style="margin-top: 60px;">
                <h2>لماذا نحن الأفضل في {area}؟</h2>
            </div>

            <div class="content" style="max-width: 800px; margin: 0 auto; text-align: right;">
                <p>نحن نفخر بكوننا الخيار الأول لخدمات {service} في منطقة {area} بإمارة {emirate_name}. فريقنا المتخصص يضمن:</p>
                
                <ul style="list-style: none; padding: 20px 0;">
                    <li style="padding: 10px 0; border-bottom: 1px solid #eee;"><i class="fas fa-check" style="color: #27ae60; margin-left: 10px;"></i> وصول سريع خلال دقائق معدودة</li>
                    <li style="padding: 10px 0; border-bottom: 1px solid #eee;"><i class="fas fa-check" style="color: #27ae60; margin-left: 10px;"></i> معدات حديثة ومتطورة</li>
                    <li style="padding: 10px 0; border-bottom: 1px solid #eee;"><i class="fas fa-check" style="color: #27ae60; margin-left: 10px;"></i> فريق مدرب ومؤهل</li>
                    <li style="padding: 10px 0; border-bottom: 1px solid #eee;"><i class="fas fa-check" style="color: #27ae60; margin-left: 10px;"></i> أسعار تنافسية</li>
                    <li style="padding: 10px 0; border-bottom: 1px solid #eee;"><i class="fas fa-check" style="color: #27ae60; margin-left: 10px;"></i> خدمة عملاء ممتازة</li>
                    <li style="padding: 10px 0;"><i class="fas fa-check" style="color: #27ae60; margin-left: 10px;"></i> ضمان على الخدمة</li>
                </ul>

                <h3 style="margin: 30px 0 15px; color: #2c3e50;">خدماتنا في {area}</h3>
                <p>نقدم مجموعة شاملة من الخدمات في منطقة {area}:</p>
                
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0;">
                    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                        <h4 style="color: #e74c3c; margin-bottom: 10px;">خدمات الونش</h4>
                        <p style="font-size: 14px;">نقل السيارات المعطلة والمتوقفة</p>
                    </div>
                    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                        <h4 style="color: #e74c3c; margin-bottom: 10px;">خدمات الطوارئ</h4>
                        <p style="font-size: 14px;">مساعدة فورية على الطريق</p>
                    </div>
                    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px;">
                        <h4 style="color: #e74c3c; margin-bottom: 10px;">نقل آمن</h4>
                        <p style="font-size: 14px;">نقل السيارات بأمان تام</p>
                    </div>
                </div>

                <h3 style="margin: 30px 0 15px; color: #2c3e50;">معلومات الاتصال</h3>
                <div style="background: linear-gradient(135deg, #e74c3c, #c0392b); color: white; padding: 30px; border-radius: 15px; text-align: center;">
                    <h3 style="color: white; margin-bottom: 20px;">اتصل بنا الآن للحصول على الخدمة في {area}</h3>
                    <p style="font-size: 24px; font-weight: bold; margin: 15px 0;">
                        <i class="fas fa-phone"></i> {phone}
                    </p>
                    <p style="margin: 10px 0;">خدمة على مدار الساعة في {emirate_name}</p>
                    <div style="margin-top: 20px;">
                        <a href="tel:+971561309910" style="background: white; color: #e74c3c; padding: 12px 24px; border-radius: 25px; text-decoration: none; font-weight: bold; margin: 0 10px;">اتصل الآن</a>
                        <a href="https://wa.me/971561309910" style="background: #25d366; color: white; padding: 12px 24px; border-radius: 25px; text-decoration: none; font-weight: bold; margin: 0 10px;">واتساب</a>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>{service} في {area}</h3>
                    <p>خدماتنا المتخصصة متوفرة في منطقة {area} وجميع أنحاء إمارة {emirate_name} على مدار الساعة.</p>
                    <div class="footer-contact">
                        <p><i class="fas fa-phone"></i> {phone}</p>
                        <p><i class="fas fa-map-marker-alt"></i> {area}، {emirate_name}</p>
                    </div>
                </div>
            </div>
            
            <div class="footer-bottom">
                <p>&copy; 2025 خدمات {service} في {area}. جميع الحقوق محفوظة.</p>
            </div>
        </div>
    </footer>

    <script src="../script.js"></script>
</body>
</html>'''

def generate_article_content(title, emirate, service):
    emirate_name = uae_locations[emirate]['name']
    phone = "0561309910"
    
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="مقال شامل عن {title} في إمارة {emirate_name} - نصائح ومعلومات مفيدة">
    <meta name="keywords" content="{title}, {service} {emirate_name}, نقل السيارات, نصائح السيارات">
    <title>{title} - دليل شامل | خدمات السيارات في {emirate_name}</title>
    
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../styles.css">
</head>
<body>
    <!-- WhatsApp Floating Button -->
    <div class="whatsapp-float">
        <a href="https://wa.me/971561309910" target="_blank">
            <i class="fab fa-whatsapp"></i>
        </a>
    </div>

    <!-- Phone Call Floating Button -->
    <div class="phone-float">
        <a href="tel:+971561309910">
            <i class="fas fa-phone"></i>
        </a>
    </div>

    <!-- Header -->
    <header class="header">
        <div class="container">
            <div class="header-top">
                <div class="contact-info">
                    <span><i class="fas fa-phone"></i> {phone}</span>
                    <span><i class="fas fa-envelope"></i> info@uae-carservice.com</span>
                </div>
            </div>
            
            <nav class="navbar">
                <div class="nav-container">
                    <div class="logo">
                        <h1><a href="../index.html"><i class="fas fa-truck"></i> خدمات نقل السيارات الإمارات</a></h1>
                    </div>
                    
                    <ul class="nav-menu">
                        <li><a href="../index.html" class="nav-link">الرئيسية</a></li>
                        <li><a href="../articles.html" class="nav-link">المقالات</a></li>
                        <li><a href="tel:+971561309910" class="nav-link btn-primary">اتصل الآن</a></li>
                    </ul>
                </div>
            </nav>
        </div>
    </header>

    <!-- Article Content -->
    <section style="padding: 150px 0 80px; background: white;">
        <div class="container">
            <article style="max-width: 800px; margin: 0 auto;">
                <header style="text-align: center; margin-bottom: 40px;">
                    <h1 style="font-size: 2.5rem; color: #2c3e50; margin-bottom: 20px;">{title}</h1>
                    <div style="color: #666; font-size: 14px;">
                        <span><i class="fas fa-calendar"></i> {datetime.now().strftime("%Y/%m/%d")}</span>
                        <span style="margin: 0 15px;">|</span>
                        <span><i class="fas fa-map-marker-alt"></i> {emirate_name}</span>
                        <span style="margin: 0 15px;">|</span>
                        <span><i class="fas fa-user"></i> خبراء السيارات</span>
                    </div>
                </header>

                <div class="article-content" style="line-height: 1.8; font-size: 16px;">
                    <h2 style="color: #2c3e50; margin: 30px 0 20px;">مقدمة</h2>
                    <p>يعتبر {service} من أهم الخدمات المتوفرة في إمارة {emirate_name}، حيث تلعب دوراً حيوياً في ضمان سلامة المركبات وراحة السائقين. في هذا المقال الشامل، سنستعرض جميع جوانب {service} في {emirate_name} ونقدم لكم دليلاً مفصلاً حول هذا الموضوع.</p>

                    <h2 style="color: #2c3e50; margin: 30px 0 20px;">أهمية {service} في {emirate_name}</h2>
                    <p>تتميز إمارة {emirate_name} بشبكة طرق متطورة وحركة مرور كثيفة، مما يجعل من {service} ضرورة حتمية لجميع أصحاب المركبات. إن توفر خدمات {service} الموثوقة يضمن:</p>
                    
                    <ul style="padding: 20px 0; padding-right: 30px;">
                        <li style="margin: 10px 0;">الاستجابة السريعة للطوارئ</li>
                        <li style="margin: 10px 0;">الحفاظ على سلامة المركبات</li>
                        <li style="margin: 10px 0;">تقليل الازدحام المروري</li>
                        <li style="margin: 10px 0;">توفير راحة البال لأصحاب السيارات</li>
                    </ul>

                    <h2 style="color: #2c3e50; margin: 30px 0 20px;">أنواع خدمات {service} المتوفرة</h2>
                    <p>تشمل خدمات {service} في {emirate_name} مجموعة واسعة من الحلول المتخصصة:</p>

                    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; margin: 20px 0;">
                        <h3 style="color: #e74c3c; margin-bottom: 15px;">1. خدمات الطوارئ</h3>
                        <p>تتوفر خدمات الطوارئ على مدار الساعة لمساعدة السائقين في الحالات العاجلة مثل أعطال المحرك، مشاكل الإطارات، ونفاد الوقود.</p>
                    </div>

                    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; margin: 20px 0;">
                        <h3 style="color: #e74c3c; margin-bottom: 15px;">2. نقل السيارات</h3>
                        <p>يشمل نقل السيارات المعطلة والسليمة باستخدام أحدث المعدات وأكثرها أماناً لضمان وصول المركبة سليمة إلى وجهتها.</p>
                    </div>

                    <div style="background: #f8f9fa; padding: 20px; border-radius: 10px; margin: 20px 0;">
                        <h3 style="color: #e74c3c; margin-bottom: 15px;">3. خدمات متخصصة</h3>
                        <p>تتضمن نقل السيارات الفاخرة، المركبات الثقيلة، والدراجات النارية بمعدات مخصصة لكل نوع.</p>
                    </div>

                    <h2 style="color: #2c3e50; margin: 30px 0 20px;">معايير اختيار مقدم الخدمة المناسب</h2>
                    <p>عند اختيار مقدم خدمة {service} في {emirate_name}، يجب مراعاة العوامل التالية:</p>

                    <table style="width: 100%; border-collapse: collapse; margin: 20px 0; background: white; box-shadow: 0 2px 10px rgba(0,0,0,0.1);">
                        <thead>
                            <tr style="background: #e74c3c; color: white;">
                                <th style="padding: 15px; text-align: right;">المعيار</th>
                                <th style="padding: 15px; text-align: right;">الأهمية</th>
                                <th style="padding: 15px; text-align: right;">التوضيح</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr style="border-bottom: 1px solid #eee;">
                                <td style="padding: 15px;">وقت الاستجابة</td>
                                <td style="padding: 15px;">عالية جداً</td>
                                <td style="padding: 15px;">يجب أن يصل خلال 30 دقيقة كحد أقصى</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #eee;">
                                <td style="padding: 15px;">التأمين</td>
                                <td style="padding: 15px;">عالية جداً</td>
                                <td style="padding: 15px;">تغطية شاملة للمركبة أثناء النقل</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #eee;">
                                <td style="padding: 15px;">المعدات</td>
                                <td style="padding: 15px;">عالية</td>
                                <td style="padding: 15px;">استخدام معدات حديثة ومناسبة</td>
                            </tr>
                            <tr style="border-bottom: 1px solid #eee;">
                                <td style="padding: 15px;">التراخيص</td>
                                <td style="padding: 15px;">عالية</td>
                                <td style="padding: 15px;">حاصل على التراخيص الرسمية</td>
                            </tr>
                            <tr>
                                <td style="padding: 15px;">السعر</td>
                                <td style="padding: 15px;">متوسطة</td>
                                <td style="padding: 15px;">أسعار عادلة وشفافة</td>
                            </tr>
                        </tbody>
                    </table>

                    <h2 style="color: #2c3e50; margin: 30px 0 20px;">نصائح مهمة لأصحاب السيارات</h2>
                    <div style="background: linear-gradient(135deg, #3498db, #2980b9); color: white; padding: 30px; border-radius: 15px; margin: 30px 0;">
                        <h3 style="color: white; margin-bottom: 20px;">احتفظ بهذه المعلومات دائماً:</h3>
                        <ul style="padding-right: 20px;">
                            <li style="margin: 10px 0;">رقم هاتف خدمة {service} الموثوقة</li>
                            <li style="margin: 10px 0;">معلومات تأمين سيارتك</li>
                            <li style="margin: 10px 0;">أرقام الطوارئ المحلية</li>
                            <li style="margin: 10px 0;">معلومات الاتصال بالأشخاص المهمين</li>
                        </ul>
                    </div>

                    <h2 style="color: #2c3e50; margin: 30px 0 20px;">الخلاصة</h2>
                    <p>{title} موضوع يهم جميع مالكي السيارات في إمارة {emirate_name}. من خلال اختيار مقدم الخدمة المناسب واتباع النصائح المذكورة، يمكنكم ضمان الحصول على خدمة ممتازة عند الحاجة.</p>

                    <div style="background: linear-gradient(135deg, #e74c3c, #c0392b); color: white; padding: 30px; border-radius: 15px; text-align: center; margin: 40px 0;">
                        <h3 style="color: white; margin-bottom: 20px;">هل تحتاج إلى {service} الآن؟</h3>
                        <p style="margin: 15px 0;">اتصل بنا للحصول على خدمة سريعة وموثوقة في {emirate_name}</p>
                        <p style="font-size: 24px; font-weight: bold; margin: 15px 0;">
                            <i class="fas fa-phone"></i> {phone}
                        </p>
                        <div style="margin-top: 20px;">
                            <a href="tel:+971561309910" style="background: white; color: #e74c3c; padding: 12px 24px; border-radius: 25px; text-decoration: none; font-weight: bold; margin: 0 10px;">اتصل الآن</a>
                            <a href="https://wa.me/971561309910" style="background: #25d366; color: white; padding: 12px 24px; border-radius: 25px; text-decoration: none; font-weight: bold; margin: 0 10px;">واتساب</a>
                        </div>
                    </div>
                </div>
            </article>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-bottom">
                <p>&copy; 2025 خدمات نقل السيارات الإمارات. جميع الحقوق محفوظة.</p>
            </div>
        </div>
    </footer>

    <script src="../script.js"></script>
</body>
</html>'''

# Create directories and generate pages
def generate_all_pages():
    base_dir = "pages"
    articles_dir = "articles"
    
    # Create directories
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
    if not os.path.exists(articles_dir):
        os.makedirs(articles_dir)
    
    page_count = 0
    
    # Generate location-service pages
    for emirate_key, emirate_data in uae_locations.items():
        emirate_dir = os.path.join(base_dir, emirate_key)
        if not os.path.exists(emirate_dir):
            os.makedirs(emirate_dir)
        
        for area in emirate_data['areas']:
            area_dir = os.path.join(emirate_dir, area.replace(' ', '-').replace('،', ''))
            if not os.path.exists(area_dir):
                os.makedirs(area_dir)
            
            for service in services:
                # Basic service page
                filename = f"{service.replace(' ', '-')}.html"
                filepath = os.path.join(area_dir, filename)
                
                content = generate_page_content(emirate_key, area, service)
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                page_count += 1
                print(f"Generated: {filepath}")
                
                # Car type specific pages
                for car_type in car_types[:3]:  # Limit to avoid too many files
                    car_filename = f"{service.replace(' ', '-')}-{car_type.replace(' ', '-')}.html"
                    car_filepath = os.path.join(area_dir, car_filename)
                    
                    car_content = generate_page_content(emirate_key, area, service, car_type)
                    
                    with open(car_filepath, 'w', encoding='utf-8') as f:
                        f.write(car_content)
                    
                    page_count += 1
                    print(f"Generated: {car_filepath}")
    
    # Generate article pages
    article_topics = [
        "أهمية خدمات نقل السيارات في الإمارات",
        "كيفية اختيار أفضل شركة ونش في دبي",
        "نصائح للتعامل مع أعطال السيارات على الطريق",
        "أنواع خدمات الطوارئ للسيارات المتوفرة",
        "كيفية الاستعداد لرحلة آمنة بالسيارة",
        "أهمية صيانة السيارة الدورية",
        "حقوق المستهلك في خدمات نقل السيارات",
        "التقنيات الحديثة في خدمات الونش",
        "كيفية تجنب عمليات الاحتيال في خدمات السيارات",
        "أفضل الممارسات لقيادة آمنة في الإمارات"
    ]
    
    for emirate_key, emirate_data in uae_locations.items():
        for topic in article_topics:
            for service in services[:3]:  # Limit services for articles
                article_title = f"{topic} - {service}"
                filename = f"{topic.replace(' ', '-').replace('؟', '').replace('،', '')}-{service.replace(' ', '-')}-{emirate_key}.html"
                filepath = os.path.join(articles_dir, filename)
                
                content = generate_article_content(article_title, emirate_key, service)
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                page_count += 1
                print(f"Generated article: {filepath}")
    
    print(f"\\nTotal pages generated: {page_count}")
    return page_count

if __name__ == "__main__":
    print("Starting page generation...")
    total_pages = generate_all_pages()
    print(f"\\nCompleted! Generated {total_pages} pages for UAE car service website.")
    print("Pages include:")
    print("- Location-specific service pages")
    print("- Car type-specific pages") 
    print("- Educational articles")
    print("- SEO-optimized content")
    print("\\nAll pages include:")
    print("- Contact number: 0561309910")
    print("- WhatsApp integration")
    print("- Mobile-responsive design")
    print("- Arabic content optimized for UAE market")