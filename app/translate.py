from flask import current_app
import requests
from flask_babel import _


def translate(text, source_language, dest_language):
    if not current_app.config['MS_TRANSLATOR_KEY']:
        return 'Error: the translation service is not configured.'

    auth = {
    'Ocp-Apim-Subscription-Key':
    current_app.config['MS_TRANSLATOR_KEY'], 
    'Ocp-Apim-Subscription-Region':
    current_app.config['MS_TRANSLATOR_REGION']
    }
    r = requests.post(
        'https://api.cognitive.microsofttranslator.com'
        '/translate?api-version=3.0&from={}&to={}'.format(
            source_language, dest_language), headers=auth, json=[{'Text': text}])
    if r.status_code != 200:
        return _('Error: the translation service failed.')
    return r.json()[0]['translations'][0]['text']

