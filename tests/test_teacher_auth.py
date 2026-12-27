import os
import unittest
from unittest.mock import patch

from fastapi import HTTPException
from fastapi.security import HTTPBasicCredentials

from src.app import app, authenticate_teacher


class TeacherAuthenticationTests(unittest.TestCase):
    def test_valid_teacher_credentials_are_accepted(self):
        credentials = HTTPBasicCredentials(username="teacher", password="secret")
        with patch.dict(
            os.environ,
            {"TEACHER_USERNAME": "teacher", "TEACHER_PASSWORD": "secret"},
        ):
            self.assertEqual(authenticate_teacher(credentials), "teacher")

    def test_invalid_teacher_credentials_are_rejected(self):
        credentials = HTTPBasicCredentials(username="student", password="wrong")
        with patch.dict(
            os.environ,
            {"TEACHER_USERNAME": "teacher", "TEACHER_PASSWORD": "secret"},
        ):
            with self.assertRaises(HTTPException) as error:
                authenticate_teacher(credentials)

        self.assertEqual(error.exception.status_code, 401)

    def test_missing_teacher_configuration_is_reported(self):
        credentials = HTTPBasicCredentials(username="teacher", password="secret")
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(HTTPException) as error:
                authenticate_teacher(credentials)

        self.assertEqual(error.exception.status_code, 503)

    def test_enrollment_mutations_require_teacher_authentication(self):
        routes = {
            route.path: route
            for route in app.routes
            if hasattr(route, "dependant")
        }

        for path in (
            "/activities/{activity_name}/signup",
            "/activities/{activity_name}/unregister",
        ):
            dependencies = routes[path].dependant.dependencies
            self.assertIn(
                authenticate_teacher,
                [dependency.call for dependency in dependencies],
            )

        self.assertEqual(routes["/activities"].dependant.dependencies, [])


if __name__ == "__main__":
    unittest.main()
