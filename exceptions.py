class WrongPasswordError(Exception):
    pass

class InvalidKeyError(Exception):
    pass

class InvalidTokenError(Exception):
    pass

class BytesError(Exception):
    pass

class FailedWriteBytes(Exception):
    pass

class NonExistentDirError(Exception):
    pass

class FailedReplaceFileError(Exception):
    pass
class FailedCopyFileError(Exception):
    pass
class AlreadyInDb(Exception):
    pass
class NonExistentEntry(Exception):
    pass

class EmptyInput(Exception):
    pass

class UserNotFoundError(Exception):
    pass

class UserExistsError(Exception):
    pass

class TooManyAttemptsError(Exception):
    pass

class FailedDeletePrivateData(Exception):
    pass

class TooShortInput(Exception):
    pass

class InvalidSalt(Exception):
    pass