class ServiceError(RuntimeError):
    pass


class RecoverableServiceError(ServiceError):
    pass


class RestartWorkflowError(RuntimeError):
    pass


class TimeoutError(RuntimeError):
    pass
