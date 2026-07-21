class AppException(Exception):
    """
    Base exception for the application.
    """

    def __init__(
        self,
        message: str,
        status_code: int = 400,
    ):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class UserAlreadyExistsException(AppException):
    def __init__(self):
        super().__init__(
            message="User already exists.",
            status_code=400,
        )


class InvalidCredentialsException(AppException):
    def __init__(self):
        super().__init__(
            message="Invalid email or password.",
            status_code=401,
        )


class UnauthorizedException(AppException):
    def __init__(self):
        super().__init__(
            message="Unauthorized.",
            status_code=401,
        )


class NotFoundException(AppException):
    def __init__(self, resource: str):
        super().__init__(
            message=f"{resource} not found.",
            status_code=404,
        )