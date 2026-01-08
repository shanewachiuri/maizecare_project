import React, { useState, useEffect, useRef } from 'react';
import { useTranslation } from 'react-i18next'; // Localization Debt Resolution
import EdgeMLService from '../services/EdgeMLService'; // Mandated Edge Computing
import OfflineSyncService from '../services/OfflineSyncService'; // Offline Capability

const FarmerDashboard = () => {
  const { t } = useTranslation();
  const [diagnosis, setDiagnosis] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  // Pillar 2: Load Mobile-Optimized Model on component mount
  useEffect(() => {
    EdgeMLService.loadModel();
    startCamera();
  }, []);

  const startCamera = async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } });
    videoRef.current.srcObject = stream;
  };

  const handleDiagnose = async () => {
    setIsProcessing(true);
    const context = canvasRef.current.getContext('2d');
    
    // Process frame for Edge Inference
    context.drawImage(videoRef.current, 0, 0, 224, 224);
    const imageElement = canvasRef.current;
    
    // 1. Perform low-latency diagnosis locally
    const result = await EdgeMLService.classify(imageElement);
    
    if (result) {
      setDiagnosis(result);
      
      // 2. Queue for Offline Synchronization and Heatmap logging
      navigator.geolocation.getCurrentPosition(async (pos) => {
        const report = {
          image: imageElement.toDataURL('image/jpeg'),
          latitude: pos.coords.latitude,
          longitude: pos.coords.longitude,
          prediction: result.disease,
          confidence: result.confidence
        };
        await OfflineSyncService.queueReport(report);
      });
    }
    setIsProcessing(false);
  };

  return (
    <div className="p-4 bg-green-50 min-h-screen">
      <header className="mb-6">
        <h1 className="text-2xl font-bold text-green-800">{t('farmer_dashboard')}</h1>
        <p className="text-gray-600 text-sm">{t('offline_ready_notice')}</p>
      </header>
      
      <div className="relative rounded-2xl overflow-hidden border-4 border-white shadow-xl bg-black aspect-square">
        <video ref={videoRef} autoPlay playsInline className="w-full h-full object-cover" />
        <canvas ref={canvasRef} width="224" height="224" className="hidden" />
      </div>

      <button 
        onClick={handleDiagnose}
        disabled={isProcessing}
        className="w-full bg-green-600 text-white font-bold py-5 mt-6 rounded-2xl shadow-lg active:scale-95 transition-transform"
      >
        {isProcessing ? t('analyzing_crop') : t('capture_and_diagnose')}
      </button>

      {diagnosis && (
        <div className="mt-8 p-6 bg-white rounded-2xl shadow-md border-l-8 border-green-500">
          <h2 className="text-xs uppercase tracking-wider text-gray-400 font-bold">{t('ai_diagnosis')}</h2>
          <p className="text-3xl font-black text-green-700">{diagnosis.disease}</p>
          
          <div className="mt-4 pt-4 border-t border-gray-100">
            <h3 className="font-bold text-gray-800">{t('treatment_advice')}</h3>
            <p className="text-gray-600 italic">
              {t(`treatment_${diagnosis.disease.replace(/\s+/g, '_').toLowerCase()}`)}
            </p>
          </div>
        </div>
      )}
    </div>
  );
};

export default FarmerDashboard;