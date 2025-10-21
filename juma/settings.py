DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'imgdb',
        'USER': 'postgres',
        'PASSWORD': 'pass',
        'HOST': 'localhost',
    }
}

import os
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')