from django.db.models.enums import TextChoices

USERS = 'apps.users'

CREATE = 'create'

USER_DELETE_SUCCESS = "User deleted successfully."

ZIPCODE_MIN_VALUE = 100000
ZIPCODE_MAX_VALUE = 999999

#URLS
USER_URL = 'users'
USER_ADDRESS_URL = 'users/address'
TOKEN_URL ='token/'
REFRESH_TOKEN_URL = 'token/refresh/'

USER_BASENAME = 'users'
USER_ADDRESS_BASENAME = 'users/address'
TOKEN_BASENAME ='token/'
REFRESH_TOKEN_BASENAME = 'token/refresh/'


class STATE(TextChoices):
    ANDHRA_PRADESH = 'Andhra Pradesh', 'Andhra Pradesh'
    ARUNACHAL_PRADESH = 'Arunachal Pradesh', 'Arunachal Pradesh'
    ASSAM = 'Assam', 'Assam'
    BIHAR = 'Bihar', 'Bihar'
    CHHATTISGARH = 'Chhattisgarh', 'Chhattisgarh'
    GOA = 'Goa', 'Goa'
    GUJARAT = 'Gujarat', 'Gujarat'
    HARYANA = 'Haryana', 'Haryana'
    HIMACHAL_PRADESH = 'Himachal Pradesh', 'Himachal Pradesh'
    JHARKHAND = 'Jharkhand', 'Jharkhand'
    KARNATAKA = 'Karnataka', 'Karnataka'
    KERALA = 'Kerala', 'Kerala'
    MADHYA_PRADESH = 'Madhya Pradesh', 'Madhya Pradesh'
    MAHARASHTRA = 'Maharashtra', 'Maharashtra'
    MANIPUR = 'Manipur', 'Manipur'
    MEGHALAYA = 'Meghalaya', 'Meghalaya'
    MIZORAM = 'Mizoram', 'Mizoram'
    NAGALAND = 'Nagaland', 'Nagaland'
    ODISHA = 'Odisha', 'Odisha'
    PUNJAB = 'Punjab', 'Punjab'
    RAJASTHAN = 'Rajasthan', 'Rajasthan'
    SIKKIM = 'Sikkim', 'Sikkim'
    TAMIL_NADU = 'Tamil Nadu', 'Tamil Nadu'
    TELANGANA = 'Telangana', 'Telangana'
    TRIPURA = 'Tripura', 'Tripura'
    UTTAR_PRADESH = 'Uttar Pradesh', 'Uttar Pradesh'
    UTTARAKHAND = 'Uttarakhand', 'Uttarakhand'
    WEST_BENGAL = 'West Bengal', 'West Bengal'

    # Union Territories
    ANDAMAN_NICOBAR = 'Andaman & Nicobar Islands', 'Andaman & Nicobar Islands'
    CHANDIGARH = 'Chandigarh', 'Chandigarh'
    DADRA_NAGAR_HAVELI_DAMAN_DIU = 'Dadra & Nagar Haveli and Daman & Diu', 'Dadra & Nagar Haveli and Daman & Diu'
    DELHI = 'Delhi', 'Delhi'
    JAMMU_KASHMIR = 'Jammu & Kashmir', 'Jammu & Kashmir'
    LADAKH = 'Ladakh', 'Ladakh'
    LAKSHADWEEP = 'Lakshadweep', 'Lakshadweep'
    PUDUCHERRY = 'Puducherry', 'Puducherry'


class UserCustomMessages:

    REQUIRED_EMAIL_OR_PHONE = "Email or phone number is required."
    REQUIRED_PASSWORD = "Password is required."
    VALIDATE_PHONE = "Enter a 10 digit valid phone number."
    VALIDATE_ZIPCODE = "Enter a valid zipcode."
    INVALID_CREDENTIALS = "Invalid credentials"
    BLOCKED_USER = "User not found."



