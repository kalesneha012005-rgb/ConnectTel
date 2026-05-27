# ConnectTel

An AI-powered customer churn prediction and retention platform for telecom companies.

## 🚀 Features

- **Churn Prediction**: ML-based customer churn risk assessment
- **Customer Management**: Browse, filter, and export customer data
- **Analytics Dashboard**: Real-time churn analytics and KPI tracking
- **SHAP Explainability**: Understand prediction factors using SHAP values
- **Business Insights**: AI-generated retention recommendations
- **Reports**: Download and manage analytics reports
- **Admin Panel**: User management and system monitoring
- **Dark Mode**: Beautiful dark-themed UI with Tailwind CSS

## 📋 Tech Stack

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **React Router** - Navigation
- **Tailwind CSS** - Styling
- **Framer Motion** - Animations
- **Recharts** - Data visualization
- **Lucide React** - Icons
- **Axios** - HTTP client
- **React Hot Toast** - Notifications
- **React Dropzone** - File upload

### Backend (Not included - external API)
- Flask/FastAPI
- Machine Learning models
- Database integration

## 📁 Project Structure

```
frontend/
├── src/
│   ├── pages/          # Page components
│   ├── components/     # Reusable components
│   ├── context/        # React context (Auth, Theme)
│   ├── App.jsx         # Main app router
│   ├── main.jsx        # Entry point
│   └── index.css       # Global styles
├── public/             # Static assets
├── package.json        # Dependencies
├── vite.config.js      # Vite configuration
└── tailwind.config.js  # Tailwind configuration
```

## 🛠️ Installation

1. Clone the repository
```bash
git clone https://github.com/snehakale0115-lab/connecttel.git
cd connecttel/frontend
```

2. Install dependencies
```bash
npm install
```

3. Start development server
```bash
npm run dev
```

4. Build for production
```bash
npm run build
```

## 📖 Pages

- **Home** - Landing page
- **Login/Register** - Authentication
- **Dashboard** - Churn analytics overview
- **Customers** - Customer data management
- **Predictions** - CSV upload and ML predictions
- **Analytics** - Deep-dive charts
- **Explainability** - SHAP interpretation
- **Insights** - AI recommendations
- **Reports** - Report generation
- **Admin** - System management
- **Settings** - User preferences
- **About** - Platform information

## 🎨 Design System

- **Color Scheme**: Purple & Blue gradient with dark theme
- **Components**: Glass-morphism cards, smooth animations
- **Typography**: Inter font family
- **Icons**: Lucide React icon library

## 🔐 Authentication

Protected routes use JWT-based authentication with:
- Login/Register endpoints
- Token refresh mechanism
- Automatic redirection for unauthorized access

## 📡 API Integration

Backend API proxy configured in `vite.config.js`:
```
/api → http://localhost:8000
```

## 📝 License

MIT License
