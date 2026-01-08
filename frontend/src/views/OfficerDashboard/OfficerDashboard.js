import React, { useState, useEffect } from 'react';
import HeatmapGL from '../components/HeatmapGL';
import { useTranslation } from 'react-i18next'; // Localization for admin

const OfficerDashboard = () => {
  const { t } = useTranslation();
  const [reports, setReports] = useState([]);
  const [stats, setStats] = useState({ total: 0, highRisk: 0 });

  useEffect(() => {
    const fetchReports = async () => {
      // Secure API call restricted by RBAC
      const response = await fetch('/api/reports/heatmap_data/', {
        headers: { 'Authorization': `Token ${localStorage.getItem('maizecare_token')}` }
      });
      const data = await response.json();
      setReports(data);
      
      // Calculate high-risk outbreak clusters 
      const highRiskCount = data.filter(r => r.confidence > 0.9).length;
      setStats({ total: data.length, highRisk: highRiskCount });
    };

    fetchReports();
    // Operational Readiness: Poll every 5 minutes for new outbreaks
    const interval = setInterval(fetchReports, 300000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="p-6 bg-gray-50 min-h-screen">
      <header className="flex justify-between items-center mb-8">
        <div>
          <h1 className="text-3xl font-extrabold text-green-900">{t('officer_surveillance')}</h1>
          <p className="text-gray-600">{t('realtime_outbreak_monitoring')}</p>
        </div>
        <div className="flex gap-4">
          <div className="bg-white p-4 rounded-lg shadow border-b-4 border-blue-500">
            <p className="text-xs text-gray-500 uppercase">{t('total_reports')}</p>
            <p className="text-2xl font-bold">{stats.total}</p>
          </div>
          <div className="bg-white p-4 rounded-lg shadow border-b-4 border-red-500">
            <p className="text-xs text-gray-500 uppercase">{t('high_risk_zones')}</p>
            <p className="text-2xl font-bold text-red-600">{stats.highRisk}</p>
          </div>
        </div>
      </header>

      <section className="bg-white p-2 rounded-2xl shadow-xl overflow-hidden">
        <HeatmapGL reports={reports} />
      </section>
      
      {/* Real-time automated alerts section [cite: 11, 41] */}
      <div className="mt-8 grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-red-50 p-6 rounded-xl border border-red-100">
          <h3 className="text-red-800 font-bold mb-2">⚠️ {t('automated_alerts')}</h3>
          <ul className="text-sm text-red-700">
            <li>• {t('alert_maize_blight_cluster_tetu')}</li>
            <li>• {t('alert_rust_outbreak_kieni')}</li>
          </ul>
        </div>
      </div>
    </div>
  );
};

export default OfficerDashboard;