import React from 'react'
import { BrowserRouter, Routes, Route, Navigate, Outlet } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'

import { AuthProvider, useAuth } from './context/AuthContext'
import { ThemeProvider } from './context/ThemeContext'

import Layout      from './components/Layout'
import HomePage    from './pages/HomePage'
import LoginPage   from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import DashboardPage from './pages/DashboardPage'
import CustomersPage from './pages/CustomersPage'
import PredictionPage from './pages/PredictionPage'
import AnalyticsPage from './pages/AnalyticsPage'
import ExplainabilityPage from './pages/ExplainabilityPage'
import InsightsPage from './pages/InsightsPage'
import ReportsPage  from './pages/ReportsPage'
import AdminPage    from './pages/AdminPage'
import SettingsPage from './pages/SettingsPage'
import AboutPage    from './pages/AboutPage'

// Guard: redirect to /login if not authenticated
function PrivateRoute() {
  const { user, loading } = useAuth()
  if (loading) return (
    <div className="min-h-screen flex items-center justify-center">
      <div className="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin" />
    </div>
  )
  return user ? <Outlet /> : <Navigate to="/login" replace />
}

// Pages metadata for TopBar title/subtitle
const PAGE_META = {
  '/dashboard':      { title: 'Dashboard',          subtitle: 'Real-time churn analytics overview' },
  '/customers':      { title: 'Customer Management', subtitle: 'Browse, filter, and export customer churn data' },
  '/predict':        { title: 'Churn Predictions',   subtitle: 'Upload CSV and run ML predictions' },
  '/analytics':      { title: 'Analytics',            subtitle: 'Deep-dive charts and model performance' },
  '/explainability': { title: 'SHAP Explainability',  subtitle: 'Understand why each customer is predicted to churn' },
  '/insights':       { title: 'Business Insights',    subtitle: 'AI-generated recommendations to reduce churn' },
  '/reports':        { title: 'Reports',              subtitle: 'Download and manage analytics reports' },
  '/admin':          { title: 'Admin Panel',          subtitle: 'User management, logs, and system status' },
  '/settings':       { title: 'Settings',             subtitle: 'Profile, notifications, and preferences' },
  '/about':          { title: 'About',                subtitle: 'ConnectTel platform overview and tech stack' },
}

function AppLayout() {
  const path = window.location.pathname
  const meta = PAGE_META[path] || { title: 'ConnectTel', subtitle: '' }
  return <Layout pageTitle={meta.title} pageSubtitle={meta.subtitle} />
}

export default function App() {
  return (
    <ThemeProvider>
      <AuthProvider>
        <BrowserRouter>
          <Routes>
            {/* Public */}
            <Route path="/"         element={<HomePage />} />
            <Route path="/login"    element={<LoginPage />} />
            <Route path="/register" element={<RegisterPage />} />
            <Route path="/forgot-password" element={<LoginPage />} />

            {/* Protected — all use Layout */}
            <Route element={<PrivateRoute />}>
              <Route element={<AppLayout />}>
                <Route path="/dashboard"      element={<DashboardPage />} />
                <Route path="/customers"      element={<CustomersPage />} />
                <Route path="/predict"        element={<PredictionPage />} />
                <Route path="/analytics"      element={<AnalyticsPage />} />
                <Route path="/explainability" element={<ExplainabilityPage />} />
                <Route path="/insights"       element={<InsightsPage />} />
                <Route path="/reports"        element={<ReportsPage />} />
                <Route path="/admin"          element={<AdminPage />} />
                <Route path="/settings"       element={<SettingsPage />} />
                <Route path="/about"          element={<AboutPage />} />
              </Route>
            </Route>

            {/* Fallback */}
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </BrowserRouter>
      </AuthProvider>
    </ThemeProvider>
  )
}
