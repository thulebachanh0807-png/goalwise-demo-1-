# GoalWise V13 — Gemini Free Tier Edition (yofi)

This release is based on the supplied **GoalWise_V13_AWS(1).zip**. Its human-centered budget logic and V8 Bank Matcher are retained. The **AWS Bedrock** integration has been replaced with a **Google Gemini REST API** backend so the team can test a Free Tier key without configuring AWS.

> Independent concept inspired by MoMo's colors. Not an official MoMo product. Does not connect payment accounts, make deposits or execute financial transactions. Bank interest rates are dated examples, not live quotes.

## What's in V13

- 3-month synthetic transaction history, refunds excluded from spending, internal transfers excluded from expenses.
- Goal setup and contextual CPI / SCOLI information.
- AI-proposed optional-category spending floors **only after confirmation**, draft budgeting and explicit budget approval.
- Recovery-mode budgeting for insufficient income: monitor spending but block saving/banking until a new feasible plan is approved.
- Tracking, synthetic transactions, notifications and manual review/correction.
- Savings journey plus embedded V8 Bank Matcher with dated indicative bank rates.
- **Export thu–chi PDF** from the budget/monitoring screen using the browser Print → **Save as PDF**. Bank options and rates are excluded from this export.
- Gemini AI tasks: suggest floors, allocate feasible budget adjustments, explain spending risk, select Bank Matcher option B from a prefiltered list.
- Offline rule-based backup for when Gemini is not configured or does not return a valid plan.

## Run on Render (already linked to GitHub)

1. Upload/commit `index.html`, `app.py`, `evidence.json`, `requirements.txt`, and README/launcher to the root of your existing repository.
2. Render Web Service should use build command `pip install -r requirements.txt` and start command **`python app.py`**. No AWS credentials or boto3 are required.
3. Under Render → Environment, keep `GEMINI_API_KEY` as a secret variable. Optional `GEMINI_MODEL=gemini-3.5-flash-lite`. If Google does not provide the model, review `/api/ai-check` and change the model to an actually supported Free Tier Flash-Lite model.
4. Delete unused `BEDROCK_MODEL_ID`, `AWS_BEARER_TOKEN_BEDROCK`, AWS runtime keys and old OpenAI keys to avoid confusion, if present. Do **not** share an API key.
5. Deploy; then visit `/api/health`, `/api/ai-check`, and test one AI interaction. **`ready: true` proves a key is set, not that requests succeeded.**
6. To reduce abuse on a public demo, `GOALWISE_AI_MAX_CALLS_PER_HOUR` defaults to 35 for the entire server. This is a basic in-memory guardrail only; production requires user authentication, request throttling and cost controls.

## Local offline preview

Open `index.html` in a browser without running a server. The user interface and deterministic finance calculations run without any API key. Browser storage is local to the browser used; demo state can be reset from the Demo screen.

## Local AI preview (Windows)

Install Python 3.10+, set `GEMINI_API_KEY` as an OS environment variable (not in the code), then double-click `START_WINDOWS.bat`. The app starts on `http://127.0.0.1:8768`.

macOS / Linux: `python3 -m pip install -r requirements.txt`, `export GEMINI_API_KEY="<private-key>"`, `python3 app.py`.

## Backend API

- `GET /api/health` — returns `ready`, `ai_ready`, `provider`, model and version; no external API call.
- `GET /api/ai-check` — checks Google's model catalog with your key; does not generate text.
- `POST /api/ai` — accepts task `floors|budget|alert|bank` and a synthetic `payload`; validates response before sending it to the UI. The key remains server-side.

The `budget` task reconciles the AI-proposed draft to the **exact feasible target reduction** without lowering protected or locked categories. The `bank` task can only return a candidate that the existing financial engine has calculated. All bank and budget results remain examples, not guarantees.

## Data and privacy

The data in `evidence.json` are historical national/regional reference points; **not granular local prices or minimum individual living costs**. CPI is not a forward forecast. The V13 bank matrix is copied from the uploaded archive and explicitly says it has not been freshly verified. The app does not silently update bank rates.

Do not enter real bank credentials, OTPs, personal identifiers, or sensitive financial information. Google Gemini's Free Tier has separate data-handling terms; use synthetic amounts for the competition demo. All actual AI inference requires a Google project that has a working API key, appropriate model access and remaining free quota. Live inference has **not** been tested in this environment.

## Verification

- Python backend compiled.
- JavaScript parsed successfully with Node.
- Browser mobile flows tested: consent → goal → budget → approve → monitor → saving journey → embedded Bank Matcher.
- PDF print action tested to include only income/expenses/cash-flow.
- Mock Gemini request and bound-check tests passed.
- Live Render deployment and actual Google inference remain to be confirmed in your account.

## Adaptive planning & unexpected expenses (30 Nov 2026)

GoalWise V13 now treats an **unrealistic deadline** as an opportunity to adjust the plan, not as a form error. Budget values continue to be calculated with deterministic arithmetic even if Gemini cannot answer.

- If a 2-month goal cannot be funded, the Plan screen displays the **monthly gap** and, when a feasible date exists within 120 months, a **longer suggested deadline**. Gemini can choose and explain one of the precomputed responses (extend, review flexible spending, increase cash flow, or monitor first). It cannot invent a bank rate, salary, date or expenditure amount.
- If the chosen goal cannot be funded even with a longer horizon, GoalWise states that no feasible date was found under the assumptions. Users can still navigate and choose a **recovery/monitoring plan**. The banking stage remains restricted until the budget is appropriate for saving.
- In Monitoring, enable simulated tracking and tap **Y tế đột xuất +500.000 ₫** to test a new health expense where the previous budget was zero. The system records the cost immediately and previews how much can be moved from **subscriptions, leisure and shopping**, respecting category locks, user-confirmed floors and spending already incurred. Housing, health, education and other essential categories are never cut to fund medical needs.
- A Gemini **adapt** task may choose the priority of flexible categories and provide an explanation, but the browser independently computes every amount and protects category bounds. Without Gemini, the same scenario works using fixed priority.
- The preview does **not** silently update the user's approved budget. Tap **Áp dụng cho tháng này** to accept. If the movable balance is insufficient, GoalWise displays the uncovered amount and the reduced savings outlook. Rejecting the preview leaves the old plan intact while actual spending remains recorded.
- The extra medical cost is a **one-off current-month scenario**. The approved baseline for following months is not overwritten. The income/expense PDF shows current recorded spending and this month's adjusted budget; future projection rows use the normal budget.
- When the user's historic amount is changed to zero, an obsolete minimum-spending input is clamped to the new current amount, preventing the older validation dead-end. Confirmation is still explicitly required to approve a plan.

**How to test:** Run Render with `python app.py`, open Plan and choose a target that exceeds savings capacity; then test the adjusted deadline and recovery navigation. After approving a sample plan, enable Monitor → choose Y tế +500.000 ₫ → inspect preview → tap Gemini explanation (optional) → confirm or decline. Use a second larger medical expense to verify that uncovered costs are explained instead of causing a crash.

**Limitations:** In-app financial information is illustrative. The scenario uses synthetic transactions, not live MoMo transaction feeds, and the price-context database cannot verify category-level expenses by location. A Free Tier model or API key may lack access/quota; successful provider inference on the user’s Render account still must be tested.


---

## PHU LUC NOP BAI BTC — Imagine the Future Workspace (01/12/2026)

**Ten nhom:** yofi  
**San pham:** GoalWise AI V13  
**Chu de:** Tro ly AI — quan ly ngan sach va tiet kiem theo muc tieu  
**Source version:** submission branch `submission-btc-2026-12-01`; bao gom front-end, back-end, du lieu minh hoa, file chay va tai lieu.

### A. Cong nghe / kien truc

| Thanh phan | Cong nghe | Vai tro |
|---|---|---|
| Front-end | HTML5, CSS3, vanilla JavaScript (file `index.html`) | Giao dien, tinh toan ngan sach va dong tien, canh bao, bieu do, theo doi muc tieu, xuat PDF qua Print |
| Back-end | Python 3.10+, `http.server.ThreadingHTTPServer` (file `app.py`) | Phuc vu giao dien, proxy Gemini API an toan phia server va kiem tra ket qua AI |
| AI | Google Gemini Generative Language REST API, `GEMINI_API_KEY` | Goi y nguong chi tieu (`floors`), ngan sach (`budget`), giai thich rui ro (`alert`), chon phuong an trong danh sach cho phep (`bank`, `adapt`) neu API duoc cau hinh va mo hinh co quyen truy cap |
| Rule-based backup | JavaScript + quy tac kiem chung | Van chay khi chua co AI, AI loi hoac tra ve de xuat khong hop le |
| Du lieu | JSON / du lieu gia lap | Bo giao dich mau, bang lai suat minh hoa va chung cu/nguon tham khao |
| Luu tru | Browser `localStorage` | Luu trang thai demo tren trinh duyet; khong phai CSDL tai khoan that |

**Thu vien ma nguon mo / phu thuoc:** `requests>=2.31,<3` (Python, theo `requirements.txt`). Ngoai ra su dung Python standard library (`json`, `os`, `http.server`, `pathlib`, `threading`, `urllib.parse`, `collections`, `datetime`, `time`, `re`) va trinh duyet web standard APIs. Front-end khong can npm, React, Vite hay bo giao dien JavaScript ben ngoai.

**Cong cu AI va cach su dung:** Gemini API dung de tao de xuat/ngon ngu giai thich; so tien va gioi han luon do cong thuc va bo xac thuc kiem tra. Trong qua trinh phat trien co su dung tro ly AI de ho tro thiet ke/giai thich/soan code; khong duoc suy ra rang moi thao tac tren giao dien deu la suy luan tu mo hinh. Ban hien tai khong su dung AWS Bedrock Runtime; thiet ke AWS truoc day chi duoc luu trong tai lieu/legacy neu co.

### B. Tai san co san, du lieu va nguon

| Tai san | Noi luu | Tinh chat/nguon |
|---|---|---|
| Giao dien, logo chu va do hoa | `index.html` | HTML/CSS tu tao, khong tai bo anh/thu vien UI ngoai |
| Bo giao dich 3 thang / nhan vat Minh Anh | Du lieu khoi tao trong `index.html` | Synthetic, khong phai giao dich MoMo thuc |
| Dataset nghien cuu | `evidence.json`, `data/evidence.json` | Nguon lich su/boi canh; doi chieu cac URL ghi trong file |
| Bang lai suat ngan hang | `data/rates.json` va so lieu minh hoa nhung trong giao dien | Snapshot co ngay, KHONG la du lieu lai suat truc tiep; phai xac minh tai ngan hang truoc khi su dung |
| Bank Matcher V8 | Nhung trong `index.html` | Ma giao dien/logic trong cung repository, ho tro so sanh phuong an; khong thuc hien gui tien |
| Ma phien ban truoc | `legacy/` | Luu de tham chieu va truy vet tien trinh phat trien, khong phai entrypoint V13 |

Cac lien ket nghien cuu goc (NSO, CFPB, SEC, NIST, quy dinh rut truoc han, ngan hang) duoc ghi tai `evidence.json`, `data/evidence.json`, `data/rates.json` va phan 'Co so de xuat va gioi han du lieu' trong giao dien. Cac tai lieu nay duoc dan nguon, khong tai ban phan noi dung co ban quyen vao repository.

### C. Cach chay tu file ZIP

1. Giai nen toan bo ZIP, giu nguyen cau truc thu muc; khong chi tai rieng `index.html` de thu AI.
2. **Xem offline:** mo `index.html` bang Chrome/Edge. Co giao dien va tinh toan quy tac; **khong co Gemini live**.
3. **Chay server/AI:** cai Python 3.10+, mo Terminal/PowerShell tai thu muc goc va chay:

   ```bash
   python -m pip install -r requirements.txt
   python app.py
   ```

4. Truy cap `http://127.0.0.1:8768`. Neu can Gemini, dat `GEMINI_API_KEY` thanh bien moi truong bi mat **truoc khi chay**; tuy chon `GEMINI_MODEL` theo model ma tai khoan Google cua ban duoc phep goi. Khong chuyen API key vao front-end hay file ZIP.
5. Kiem tra `/api/health` va `/api/ai-check`; nhan `ready:true` o health chi co nghia key duoc khai bao, khong bao dam AI sinh phan hoi thanh cong. Thu tuong tac `AI goi y muc chi` va `Tao de xuat` de xac nhan.
6. **Windows**: co the chay `START_WINDOWS.bat`. **macOS/Linux**: chay `bash START_MAC_LINUX.sh` (sau khi export bien moi truong neu dung AI).
7. **Render:** build `pip install -r requirements.txt`, start `python app.py`; khai bao key qua Environment, khong commit key len GitHub.

**Bien moi truong:** `GEMINI_API_KEY` (tuy chon, can cho AI truc tuyen), `GEMINI_MODEL` (tuy chon, phu thuoc quyen model), `GOALWISE_AI_MAX_CALLS_PER_HOUR` (gioi han so request), `PORT` hoac `GOALWISE_PORT` (mac dinh local 8768). 

### D. Danh sach file trong ZIP

```text
README.md                       Tai lieu chinh, cong nghe, phu thuoc, tai san, AI, cach chay
index.html                      Giao dien V13 va Bank Matcher V8 nhung
app.py                          Python server + API AI co kiem tra
requirements.txt                Python dependency
build.py                        Kiem tra bundle V13
START_WINDOWS.bat               Launcher Windows
START_MAC_LINUX.sh              Launcher macOS/Linux
HUONG_DAN_NHANH.txt             File ghi chu phien ban cu (README nay moi la ban nop BTC)
evidence.json                   Nguon tham khao cua V13
data/evidence.json              Du lieu tham chieu
 data/rates.json                Du lieu lai suat minh hoa
legacy/                         Source phien ban cu de tham chieu
.gitignore                      Loai file moi truong/key/pyc
```

### E. Gioi han demo, bao mat va kha nang tai lap

- Day la san pham mau doc lap cua nhom yofi, khong phai tinh nang chinh thuc cua MoMo; chua ket noi tai khoan MoMo, API ngan hang hay thuc hien giao dich/gửi tiền.
- Khong nhap mat khau, OTP, so tai khoan hay du lieu tai chinh ca nhan that; thu nghiem voi du lieu gia lap.
- AI online phu thuoc API key, quyen model, quota va ket noi Google; khong bao dam trong moi moi truong. Che do offline van chay bang quy tac.
- Giao dich giam sat va canh bao la mo phong. De xuat tai chinh khong duoc xem la tu van dau tu hoac bao dam ket qua.
- Lai suat va benchmark chi mang tinh tham khao theo thoi diem thu thap, khong phai thong tin live.
- Khong dua `.env`, secret hay API token vao ZIP. `README.md` va `requirements.txt` la dau moi tai lap/kiem tra san pham.
