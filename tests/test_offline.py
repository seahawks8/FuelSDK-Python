"""
Tests that run without Marketing Cloud credentials or network access.
The live tests are in FuelSDK/Public_WebAppTests.
"""
from unittest import TestCase

import jwt

from FuelSDK import ET_Client

APP_SIGNATURE = 'offline-test-app-signature-at-least-32-bytes'
PARAMS = {
    'clientid': 'id',
    'clientsecret': 'secret',
    'appsignature': APP_SIGNATURE,
    # set explicitly so nothing is looked up over the network
    'soapendpoint': 'https://webservice.exacttarget.com/Service.asmx',
    'baseapiurl': 'https://www.exacttargetapis.com',
    'authenticationurl': 'https://auth.exacttargetapis.com/v1/requestToken?legacy=1',
    'useOAuth2Authentication': 'False',
}


def app_jwt(key):
    user = {'oauthToken': 'tok', 'internalOauthToken': 'internal', 'expiresIn': 3600, 'refreshToken': 'refresh'}
    return jwt.encode({'request': {'user': user}}, key, algorithm='HS256')


class TestJwtParam(TestCase):

    def test_signed_jwt_is_decoded(self):
        client = ET_Client(False, False, dict(PARAMS, jwt=app_jwt(APP_SIGNATURE)))

        self.assertEqual('tok', client.authToken)
        self.assertEqual('internal', client.internalAuthToken)
        self.assertEqual('refresh', client.refreshKey)
        self.assertIsNotNone(client.soap_client)

    def test_jwt_signed_with_wrong_key_is_rejected(self):
        bad = app_jwt('some-other-signature-that-is-32-bytes-long')

        self.assertRaises(jwt.InvalidSignatureError, ET_Client, False, False, dict(PARAMS, jwt=bad))

    def test_jwt_is_rejected_when_appsignature_is_the_template_placeholder(self):
        for placeholder in ('none', 'None', ' ', ''):
            # padded so the rejection comes from the guard, not from PyJWT's key-length check
            forged = app_jwt(placeholder.ljust(32, '\0'))
            params = dict(PARAMS, appsignature=placeholder, jwt=forged)

            with self.assertRaisesRegex(Exception, 'appsignature is not set'):
                ET_Client(False, False, params)
