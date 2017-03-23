class ServiceError(RuntimeError):
    pass


class RecoverableServiceError(ServiceError):
    pass


class TimeoutError(RuntimeError):
    pass
