# Numerical Methods Project

## التشغيل

### نسخة Tkinter

افتح الفولدر في VS Code وشغّل:

```powershell
py main.py
```

### نسخة Streamlit

ثبّت المتطلبات وشغّل نسخة الويب:

```powershell
pip install -r requirements.txt
streamlit run app.py
```

للنشر والمشاركة بلينك: ارفع الفولدر على GitHub، وبعدين اربطه بـ Streamlit Community Cloud واختار `app.py` كملف التشغيل.

## تقسيم الملفات

- `main.py`: ملف التشغيل الأساسي لنسخة Tkinter، بيستدعي الـ GUI.
- `gui.py`: واجهة Tkinter، ماشية خطوة خطوة: اختيار الطريقة، إدخال البيانات، اختيار شرط التوقف، وعرض النتيجة.
- `app.py`: نسخة Streamlit للويب، بنفس الخطوات ونفس الحسابات.
- `core.py`: الجزء المشترك بين Tkinter و Streamlit، بيربط اختيار المستخدم بالطريقة المناسبة.
- `helpers.py`: دوال مساعدة زي تحويل الدالة النصية لدالة Python وشروط التوقف.
- `requirements.txt`: المتطلبات اللازمة لتشغيل نسخة Streamlit.
- `bisection.py`: طريقة Bisection.
- `secant.py`: طريقتا Secant و Modified Secant.
- `newton_raphson.py`: طريقة Newton-Raphson.
- `jacobi_seidel.py`: طريقتا Jacobi و Gauss-Seidel.
- `regression.py`: Linear Regression و Exponential Regression و Quadratic Regression.

## ملف الـ GUI بيتعمل إزاي؟

ملفات الواجهة (`gui.py` و `app.py`) مش بتحسب الطرق بنفسها. الواجهة ماشية خطوة خطوة:

1. المستخدم يختار واحدة من الخمس طرق.
2. لو الطريقة فيها اختيارين، الواجهة تسأله يختار أنهي واحدة، زي Secant أو Modified Secant.
3. المستخدم يدخل البيانات اللي الطريقة محتاجاها بس.
4. في الطرق التكرارية، المستخدم يختار يوقف بعدد iterations، أو يدخل tolerance، أو يسيبها default لحد ما `f(x)` تقرب من الصفر.
5. الواجهة تبعت الاختيارات لـ `core.py`، وهو يستدعي دالة الطريقة المناسبة من ملفها، وبعدين تعرض النتيجة.

الخانات فاضية في الأول، فالمستخدم هو اللي يدخل الدالة والقيم وشرط التوقف بنفسه. وفي Newton-Raphson خانة `f'(x)` اختيارية: لو المستخدم كتبها الكود بيستخدمها، ولو سابها فاضية الكود بيحسب مشتقة عددية تقريبية `(f(x+h) - f(x-h)) / (2h)` من غير أي مكتبة مشتقات خارجية.

يعني الحسابات منفصلة في ملفات الطرق، و `core.py` بيربط الواجهتين بالحسابات من غير تكرار.
