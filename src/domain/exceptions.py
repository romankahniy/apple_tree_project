class DomainException(Exception):
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(message)


class CannotPickLastRedAppleError(DomainException):
    def __init__(self):
        super().__init__(
            code="CANNOT_PICK_LAST_RED_APPLE",
            message="Cannot pick the last red apple on the tree"
        )


class CannotPickGreenAppleError(DomainException):
    def __init__(self):
        super().__init__(
            code="CANNOT_PICK_GREEN_APPLE",
            message="Cannot pick a green apple if there are fewer than 2 greens on the tree"
        )


class AppleAlreadyPickedError(DomainException):
    def __init__(self):
        super().__init__(
            code="APPLE_ALREADY_PICKED",
            message="Cannot pick an already picked apple"
        )


class MustHaveAtLeastOneAppleError(DomainException):
    def __init__(self):
        super().__init__(
            code="MUST_HAVE_AT_LEAST_ONE_APPLE",
            message="There must always remain at least one apple of any color on the tree"
        )
