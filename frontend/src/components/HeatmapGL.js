import React, { useEffect, useRef } from 'react';
import L from 'leaflet';
import 'leaflet.heat'; // Heatmap plugin refactored for WebGL context

const HeatmapGL = ({ reports }) => {
  const mapContainerRef = useRef(null);
  const mapInstanceRef = useRef(null);

  useEffect(() => {
    // Initialize map centered on Nyeri County [cite: 1, 8]
    if (!mapInstanceRef.current) {
      mapInstanceRef.current = L.map(mapContainerRef.current, {
        preferCanvas: true // Force Canvas/WebGL rendering for markers
      }).setView([-0.42, 36.95], 10);

      L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors'
      }).addTo(mapInstanceRef.current);
    }

    // Process reports into WebGL-ready coordinates
    // Structure: [lat, lng, intensity/confidence]
    const heatData = reports.map(report => [
      parseFloat(report.latitude),
      parseFloat(report.longitude),
      parseFloat(report.confidence) * 1.5 // Scale intensity by AI confidence [cite: 9]
    ]);

    // Refactor: Migrate from standard DOM layers to Canvas/WebGL HeatLayer
    const heatLayer = L.heatLayer(heatData, {
      radius: 20,
      blur: 15,
      maxZoom: 13,
      gradient: { 0.4: 'blue', 0.6: 'lime', 0.8: 'yellow', 1.0: 'red' }
    }).addTo(mapInstanceRef.current);

    // Cleanup layer on update to prevent memory leaks
    return () => {
      if (mapInstanceRef.current) {
        mapInstanceRef.current.removeLayer(heatLayer);
      }
    };
  }, [reports]);

  return (
    <div 
      ref={mapContainerRef} 
      className="w-full h-[600px] rounded-xl shadow-inner border-2 border-green-200" 
    />
  );
};

export default HeatmapGL;