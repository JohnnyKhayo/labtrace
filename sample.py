import re

class Sample:
    """Represents a lab sample."""

    STATUSES = ["Collected", "Processing", "Completed", "Archived"]

    def __init__(self, sample_id, sample_type, collected_by, status="Collected", notes=""):
        self.sample_id = sample_id.strip()
        self.sample_type = sample_type.strip()
        self.collected_by = collected_by.strip()
        self.status = status
        self.notes = notes.strip()
        
#  validate sample information
    def is_valid(self):
        """Return an error message if invalid, otherwise return empty string."""
        if not self.sample_id:
            return "Sample ID is required."
        
        if not re.fullmatch(r"[A-Za-z0-9\-]+", self.sample_id):
            return "Sample ID can only contain letters, numbers, and hyphens."
        
        if not self.sample_type:
            return "Sample type is required."
        
        if not re.search(r"[A-Za-z]", self.sample_type):
            return "Sample type must contain at least one letter."
        
        if not self.collected_by:
            return "Collected by is required."
        
        if not re.search(r"[A-Za-z]", self.collected_by):
            return "Collected by must contain at least one letter."
        
        if self.status not in self.STATUSES:
            return "Invalid status."
        return ""

#    change the a sample status.
    def move_to(self, new_status):
        """Change the sample status to a new valid status."""
        if new_status not in self.STATUSES:
            raise ValueError(f"Invalid status: {new_status}")
        self.status = new_status