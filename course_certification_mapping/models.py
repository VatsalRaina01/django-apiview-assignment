from django.db import models
from core.models import AbstractTimestampModel
from course.models import Course
from certification.models import Certification

class CourseCertificationMapping(AbstractTimestampModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="course_certification_mapping")
    certification = models.ForeignKey(Certification, on_delete=models.CASCADE, related_name="course_certification_mapping")
    primary_mapping = models.BooleanField(default=False)

    class Meta:
        unique_together = ('course', 'certification')

    def __str__(self):
        return f"{self.course} -> {self.certification}"
