import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';

i18n.use(initReactI18next).init({
  resources: {
    en: {
      translation: {
        "landing_subtitle": "AI-Powered Early Detection for Nyeri Farmers",
        "email_label": "Email Address",
        "password_label": "Password",
        "login_button": "Login",
        "invalid_credentials": "Login failed. Please check your details."
      }
    },
    sw: {
      translation: {
        "landing_subtitle": "Ugunduzi wa Magonjwa ya Mahindi kwa Nguvu ya AI",
        "email_label": "Barua Pepe",
        "password_label": "Nenosiri",
        "login_button": "Ingia Sasa",
        "invalid_credentials": "Imeshindwa. Tafadhali kagua maelezo yako."
      }
    }
  },
  lng: "en",
  fallbackLng: "en"
});