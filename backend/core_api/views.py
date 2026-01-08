from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import DiseaseReport, AlertLog
from .serializers import DiseaseReportSerializer
from ml_service.inference import predict_disease # The Phase One AI Core
from .utils import send_push_notification # Utility for real-time alerts [cite: 24]

class SynchronizedReportViewSet(viewsets.ModelViewSet):
    queryset = DiseaseReport.objects.all()
    serializer_class = DiseaseReportSerializer

    def create(self, request, *args, **kwargs):
        # 1. Receive Synced Data from Offline Storage
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        report = serializer.save(farmer=request.user)

        # 2. Trigger High-Accuracy Cloud Inference
        # This overrides the preliminary Edge diagnosis for the final record
        diagnosis, confidence = predict_disease(report.image.path)
        
        report.ai_prediction = diagnosis
        report.confidence = confidence
        report.save()

        # 3. Automated Alert Logic for High-Risk Zones [cite: 11, 24, 36]
        if confidence >= 0.90 and diagnosis != 'Healthy':
            self.trigger_officer_alert(report)

        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def trigger_officer_alert(self, report):
        """
        Mandate: Agricultural officers will receive alerts about high-risk areas[cite: 36].
        """
        alert_msg = f"High-risk {report.ai_prediction} outbreak detected near GPS: {report.latitude}, {report.longitude}"
        
        # Log alert for the Officer Dashboard [cite: 24]
        AlertLog.objects.create(
            report=report,
            message=alert_msg,
            severity='High'
        )

        # Send push notification to officers assigned to this sub-county [cite: 36, 41]
        send_push_notification(role='Agricultural_Officer', message=alert_msg)