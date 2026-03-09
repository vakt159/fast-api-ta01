
class ProductBaseExceptions(BaseException):
    pass

class WrongIdException(ProductBaseExceptions):
    pass

class ProductNotFoundException(ProductBaseExceptions):
    pass