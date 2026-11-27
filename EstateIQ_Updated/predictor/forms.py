from django import forms

# ---- Dropdown values (must be EXACTLY the same as the values the model was trained on) ----
LOCATIONS = [
    "agra", "ahmedabad", "aurangabad", "badlapur", "bangalore", "bhiwadi", "bhubaneswar",
    "chandigarh", "chennai", "coimbatore", "dehradun", "faridabad", "ghaziabad", "goa",
    "greater-noida", "guntur", "gurgaon", "guwahati", "hyderabad", "jaipur", "jamshedpur",
    "kalyan", "kanpur", "kochi", "kolkata", "lucknow", "mangalore", "mohali", "mumbai",
    "nagpur", "nashik", "navi-mumbai", "new-delhi", "noida", "other", "palghar", "panchkula",
    "patna", "pune", "raipur", "ranchi", "siliguri", "sonipat", "surat", "thane", "thrissur",
    "vadodara", "varanasi", "vijayawada", "visakhapatnam", "zirakpur",
]
FURNISHING = ["Furnished", "Semi-Furnished", "Unfurnished", "Unknown"]
TRANSACTION = ["New Property", "Resale", "Rent/Lease", "Other", "Unknown"]
OWNERSHIP = ["Freehold", "Leasehold", "Co-operative Society", "Power Of Attorney", "Unknown"]
FACING = ["East", "North", "North - East", "North - West", "South",
          "South - East", "South -West", "West", "Unknown"]


def make_choices(values):
   
    return [(v, v.replace("-", " ").title() if v.islower() else v) for v in values]


class HouseForm(forms.Form):
    """The inputs of a house.
    If you add or remove a field here, also change FEATURES in ml_model.py
    and the fields in models.py."""
    location = forms.ChoiceField(label="City", choices=make_choices(LOCATIONS))
    area = forms.FloatField(label="Carpet Area (sq ft)", min_value=1)
    floor = forms.IntegerField(label="Floor number", min_value=0, initial=1)
    bathrooms = forms.IntegerField(label="Bathrooms", min_value=1, initial=1)
    balcony = forms.IntegerField(label="Balcony", min_value=0, initial=0)
    furnishing = forms.ChoiceField(label="Furnishing", choices=make_choices(FURNISHING))
    transaction = forms.ChoiceField(label="Transaction", choices=make_choices(TRANSACTION))
    ownership = forms.ChoiceField(label="Ownership", choices=make_choices(OWNERSHIP))
    facing = forms.ChoiceField(label="Facing", choices=make_choices(FACING))
