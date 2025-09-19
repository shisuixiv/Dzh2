from rest_framework.routers import DefaultRouter
from .views import CarTransmissionViewsSetsAPI, CarTyprviewsetsAPI, CArViewsetsAPI

router = DefaultRouter()
router.register("car", CArViewsetsAPI, basename="car")
router.register("transmissions", CarTransmissionViewsSetsAPI, basename="transmission")
router.register("car-types", CarTyprviewsetsAPI, basename="car-type")

urlpatterns = router.urls
