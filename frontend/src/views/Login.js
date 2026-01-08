import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useTranslation } from 'react-i18next'; // Handles Localization [cite: 41, 49]

const Login = () => {
  const { t, i18n } = useTranslation();
  const [credentials, setCredentials] = useState({ email: '', password: '' });
  const [error, setError] = useState('');
  const navigate = useNavigate();

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      // Connecting to the hardened Django REST API
      const response = await fetch('/api/auth/token/login/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(credentials),
      });

      if (response.ok) {
        const data = await response.json();
        localStorage.setItem('maizecare_token', data.auth_token);
        // Redirect logic follows RBAC: Farmers -> Upload, Officers -> Heatmap
        navigate('/dashboard');
      } else {
        setError(t('invalid_credentials'));
      }
    } catch (err) {
      setError(t('connection_error'));
    }
  };

  return (
    <div className="flex min-h-screen items-center justify-center bg-green-50">
      <div className="w-full max-w-md p-8 bg-white rounded-2xl shadow-xl border border-green-100">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-green-700">MaizeCare</h1>
          <p className="text-gray-500 mt-2">{t('landing_subtitle')}</p>
        </div>

        <form onSubmit={handleLogin} className="space-y-4">
          <input
            type="email"
            placeholder={t('email_label')}
            className="w-full p-3 border rounded-lg focus:ring-2 focus:ring-green-500"
            onChange={(e) => setCredentials({...credentials, email: e.target.value})}
            required
          />
          <input
            type="password"
            placeholder={t('password_label')}
            className="w-full p-3 border rounded-lg focus:ring-2 focus:ring-green-500"
            onChange={(e) => setCredentials({...credentials, password: e.target.value})}
            required
          />
          <button className="w-full py-3 bg-green-600 text-white font-bold rounded-lg hover:bg-green-700">
            {t('login_button')}
          </button>
        </form>

        <div className="mt-6 flex justify-center gap-4">
          <button onClick={() => i18n.changeLanguage('en')} className="text-sm text-green-600 underline">English</button>
          <button onClick={() => i18n.changeLanguage('sw')} className="text-sm text-green-600 underline">Kiswahili</button>
        </div>
      </div>
    </div>
  );
};

export default Login;