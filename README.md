# VOLTRIX — Smart EV Charging Ecosystem

O'zbek tilidagi elektromobil quvvatlash ekotizimi uchun demo mahsulot.

## Ilovalar
- **Web demo** — React + TypeScript + Vite; mijoz interfeysi va biznes boshqaruv paneli.
- **Mobile starter** — Expo / React Native.
- **Backend starter** — Django REST Framework.

## Web demo
```bash
cd apps/web
npm install
npm run dev
```

## Mobile
```bash
cd apps/mobile
npm install
npx expo start
```

## Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Barcha ko'rsatilgan stansiya, sessiya va moliyaviy ma'lumotlar demo uchun. QR kamera, haqiqiy to'lov va charger/OCPP ulanishi keyingi integratsiya bosqichida ulanadi.
