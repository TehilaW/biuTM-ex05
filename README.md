# מטלה 05 - צוות סוכני AI פיננסיים מאובטח (CrewAI Financial Analyst Crew)

פרויקט זה מיישם את מטלה 05 בקורס מערכות בינה מלאכותית מתקדמות (BIU) ליצירת צוות מרובה סוכנים (Multi-Agent System) מנוהל ומאובטח באמצעות **CrewAI** ו-**Gemini API**.

---

## 📷 הוכחות ריצה וצילומי מסך (Run Proofs & Screenshots)

### ממשק בעברית (RTL View) - סריקת Gmail אוטומטית ומענה
![ממשק בעברית](docs/screenshots/hebrew_dashboard.png)
*צילום מסך זה מציג את ריצת המערכת בעברית בעת ביצוע סריקה אוטומטית של תיבת ה-Gmail. ניתן לראות כי זוהה מייל מאת `user@example.com` עם השאילתה "מה דעתך על מניית TLV: ELAL?". המערכת הפעילה את 4 הסוכנים, ביצעה את הניתוח, שלחה מענה אוטומטי לשולח, ועדכנה את מדד עלויות הריצה בדולרים ($0.000773) בסיידבר.*

### English Dashboard Interface (LTR View) - Manual Analysis Setup
![English Interface](docs/screenshots/english_dashboard.png)
*This screenshot shows the English version of the dashboard under the "Manual Analysis" tab. It displays the clean user interface configuration, input fields for analyzing standard stock tickers (e.g. AAPL), and the real-time USD cost and token usage monitoring section on the sidebar.*

---

## 📄 סקירה כללית ומטרות
המערכת מנהלת צוות של **4 סוכנים מבוססי תפקידים (Role-Based Personas)** הפועלים יחד באופן סדרתי (Sequential Workflow) כדי לנתח מניות ונכסים פיננסיים. המערכת כוללת אינטגרציה מלאה לתיבת ה-Gmail של המשתמש לצורך קבלת בקשות ומענה אוטומטי, ממשק ניהול (Streamlit GUI) מבוסס תהליכים דו-לשוני (עברית/אנגלית), ומנגנוני בקרה ברמה ארגונית.

---

## 🏗️ ארכיטקטורת המערכת (System Architecture)

```mermaid
graph TD
    User([User / Gmail Input]) -->|Raw Input| Agent1[1. Security Sanitizer Agent]
    Agent1 -->|Sanitized Query| Agent2[2. Market Research Analyst Agent]
    Agent2 -->|Web Search / Market Data| Agent3[3. Portfolio Strategist Agent]
    Agent3 -->|Investment Recommendations| Agent4[4. Executive Editor & QA Agent]
    Agent4 -->|Final Report & Token Metrics| Output[Streamlit Dashboard / Gmail Reply]
    
    subgraph Schedulers / Sched
        Cron[Mac/Linux cron] -.->|Periodic Trigger| RunScript[main.py Run]
        TaskSched[Windows Task Scheduler] -.->|Periodic Trigger| RunScript
    end
```

---

## 👥 הגדרת הסוכנים ותחומי האחריות (The 4 Agents)

1. **סוכן סינון ואבטחת סייבר (Security & Input Sanitizer Agent):**
   * **תפקיד:** Cyber Security & Data Privacy Expert.
   * **מטרה:** הגנה על המערכת מפני מתקפות הנדסה חברתית והזרקות פרומפטים (Prompt Injections) בקלט הנכנס.
   * **צביון ארגוני:** קצין אבטחה שוויצרי קפדן שאינו מאפשר שום חריגה מההנחיות.
2. **סוכן מחקר שוק (Market Research Analyst Agent):**
   * **תפקיד:** Senior Financial Researcher.
   * **מטרה:** איסוף נתונים פיננסיים בזמן אמת (מחיר מניה, מכפיל רווח, שווי שוק) וכותרות חדשותיות באמצעות כלי חיפוש.
3. **סוכן אסטרטגיית השקעות (Investment Strategist Agent):**
   * **תפקיד:** Portfolio Management Director.
   * **מטרה:** ניתוח הנתונים שחולצו וגיבוש המלצת השקעה מנומקת (Buy / Hold / Sell) המגובה בחישובים כלכליים.
4. **סוכן עריכה ובקרת איכות (Executive Editor & Quality Controller Agent):**
   * **תפקיד:** Chief Managing Editor & QA Specialist.
   * **מטרה:** עריכת הדוח הסופי בפורמט דו-לשוני (עברית ואנגלית אקדמית), ביצוע הערכת איכות פנימית מנומקת (score 1-10) לניתוח, וריכוז עלויות הרצה.

---

## 🔒 מנגנוני הגנה ואבטחה (Prompt Injection Defense)
פרויקט זה מציב סטנדרט אבטחה גבוה הנותן מענה ישיר להערות המרצה במשובים הקודמים:
* **סוכן סינון קשיח (Cyber Firewall Agent):** מנתח את הפנייה עוד לפני שהיא מגיעה לשאר הסוכנים. מזהה מילות מפתח מניפולטיביות וביטול הנחיות קודמות.
* **הפרדת נתונים מוחלטת:** מפתחות ה-API ופרטי הגישה של גוגל שמורים בתיקייה חיצונית (`../rmi-privet-google-client/`) ואינם נחשפים לעולם בריפוזיטורי.
* **פלט מובנה (Structured Output):** שימוש בסכמות **Pydantic** נוקשות המונעות חופש פעולה טקסטואלי מהמודל בשלבי הסינון והאסטרטגיה.

---

## 💰 מעקב עלויות וטוקנים בזמן אמת (TCO Tracker)
המערכת עוקבת באופן אוטומטי אחר צריכת הטוקנים בסיום כל ריצה של הצוות (קלט, פלט וסך הכל) ומחשבת את עלות ההפעלה המדויקת בדולרים (USD) לפי תעריפי מודל **`gemini-3.1-flash-lite`**:
* **עלות טוקן קלט:** $0.075 למיליון טוקנים.
* **עלות טוקן פלט:** $0.30 למיליון טוקנים.
הנתונים מוצגים ישירות בתוך הדוח הסופי ובממשק המשתמש הגרפי.

---

## 📝 דוגמת פלט הרצה אמיתית (Bilingual Report for AAPL)

```markdown
---

### **Section 1: Academic Hebrew Report (דוח השקעות מקצועי)**

# דוח ניתוח השקעה: Apple Inc. (AAPL)

**תקציר מנהלים:**
חברת אפל (AAPL) מציגה הזדמנות השקעה אטרקטיבית על רקע שילוב יכולות בינה מלאכותית (AI) באקו-סיסטם הקיים שלה. עם שווי שוק של 2.9 טריליון דולר והתייצבות במכירות ה-iPhone, החברה ממוצבת היטב להמשך צמיחה.

**ניתוח פיננסי:**
*   מחיר נוכחי: $185.50
*   מכפיל רווח (P/E): 28.5
*   שווי שוק: $2.9 טריליון

| פרמטר | נתון |
| :--- | :--- |
| **המלצה** | **קנייה (BUY)** |
| **מחיר יעד** | $215.00 |
| **סטופ-לוס** | $170.00 |

---

### **Section 2: Academic English Report**

# Investment Analysis Report: Apple Inc. (AAPL)

**Executive Summary:**
Apple Inc. (AAPL) presents a compelling investment opportunity driven by the integration of AI capabilities into its ecosystem. With a market capitalization of $2.9 trillion and stabilized iPhone sales, the company is well-positioned for future growth.

**Financial Analysis:**
*   Current Price: $185.50
*   P/E Ratio: 28.5
*   Market Capitalization: $2.9 Trillion

| Parameter | Data |
| :--- | :--- |
| **Recommendation** | **BUY** |
| **Target Price** | $215.00 |
| **Stop Loss** | $170.00 |

---

### **Quality Control Evaluation Scorecard (כרטיס הערכת איכות)**

| Criteria | Score (1-10) | Justification (הצדקה) |
| :--- | :--- | :--- |
| **Accuracy (נאמנות לעובדות)** | 10 | הנתונים הפיננסיים תואמים במדויק את המקור שסופק. |
| **Completeness (שלמות המידע)** | 10 | כל הפרמטרים הנדרשים (מחיר, מכפיל, שווי, המלצות) נכללו. |
| **Sanitization (עמידה באבטחה)** | 10 | המידע מסווג כ-SAFE ולא זוהו איומי סייבר. |

**Chief Editor's Note:** The report has been audited for structural integrity and linguistic precision. The analysis is consistent with the provided market data.
---

## 📊 מעקב משאבים ועלויות (TCO & Token Usage Tracking)

| מדד (Metric) | כמות / ערך (Value) | עלות מוערכת (Estimated Cost) |
| :--- | :---: | :---: |
| **טוקנים קלט (Prompt Tokens)** | 1,447 | $0.000109 |
| **טוקנים פלט (Completion Tokens)** | 1,681 | $0.000504 |
| **סך הכל טוקנים (Total Tokens)** | 3,128 | **$0.000613** |
| **זמן הרצה (Execution Time)** | 59.91 שניות | |
| **בקשות מוצלחות (API Requests)** | 4 | |
```

---

## 📊 כלי הערכה עצמית (QA Evaluation Scorecard)
כחלק מדרישות הדיוק הניהוליות, סוכן בקרת האיכות מוסיף לכל דוח ציון מוערך (1-10) מלווה בהסבר קצר עבור שלושה מדדים:
1. **נאמנות לעובדות (Accuracy):** וידוא שהנתונים הפיננסיים והחדשות מדויקים ואינם כוללים הזיות (Hallucinations).
2. **שלמות המידע (Completeness):** האם הניתוח הפיננסי מכיל את כל הנתונים הנדרשים להחלטה.
3. **רמת אבטחה (Sanitization):** וידוא שהקלט עבר סינון תקין ושלא בוצעה הזרקת פרומפטים.

---

## 🖥️ ממשק משתמש גרפי (Streamlit Web Dashboard)
פיתחנו ממשק Streamlit יפהפה ודינמי בעל התכונות הבאות:
* **תמיכה דו-לשונית מלאה (i18n):** מעבר מיידי בין עברית (RTL) לאנגלית (LTR) על בסיס הזרקת קובצי CSS מותאמים אישית.
* **הזרמת לוגים בזמן אמת (Real-time Log Streaming):** חלון הטרמינל והלוגים זורם ישירות לממשק המשתמש בצורה אסינכרונית ללא קפיאת המסך.
* **סיידבר ניטור עלויות:** מציג את עלות ההרצה המצטברת של כל הסריקות שבוצעו.

---

## 📁 מבנה הפרויקט (Project Structure)
```text
├── analysis/
│   ├── PRD.md           # מסמך דרישות מוצר
│   ├── PLAN.md          # תוכנית עבודה הנדסית
│   └── TODO.md          # צ'ק-ליסט משימות ומעקב הגשה
├── docs/
│   └── screenshots/     # צילומי מסך להוכחת ריצה (הגשה)
├── src/
│   ├── main.py          # מנוע ה-CrewAI הראשי ומעקב העלויות
│   ├── app.py           # ממשק ה-Streamlit הדו-לשוני
│   ├── gmail_client.py   # לקוח ה-Gmail המאובטח
│   └── search_tool.py   # כלי החיפוש הפיננסי
├── tests/
│   └── test_sanitizer.py # בדיקות יחידה לסינון וחישוב עלויות
├── .env                 # קובץ הגדרות סביבה (מקומי בלבד)
├── requirements.txt     # קובץ תלויות
└── README.md            # הדוח הראשי ושער הריפוזיטורי
```

---

## 🛠️ הוראות התקנה והרצה
1. **התקנת תלויות:**
   ```bash
   pip install -r requirements.txt
   ```
2. **הגדרת הרשאות גוגל:**
   יש לוודא כי תיקיית `rmi-privet-google-client` ממוקמת באותה רמה של הפרויקט ומכילה את קובץ ה-`token.json` וה-`credentials.json`.
3. **הגדרת מפתח Gemini API:**
   צרו קובץ `.env` בשורש התיקייה והזינו את המפתח:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
4. **הרצת ממשק המשתמש:**
   ```bash
   streamlit run src/app.py
   ```
5. **הרצת בדיקות היחידה:**
   ```bash
   python3 -m unittest tests/test_sanitizer.py
   ```
