class ErrorNegocio(Exception):
    """Error controlado con código HTTP semántico.

    Se lanza desde servicios/repositorios y se convierte en una respuesta
    JSON `{"detail": "..."}` sin trazas internas ni datos sensibles.
    """

    def __init__(self, mensaje: str, status_code: int = 400):
        super().__init__(mensaje)
        self.mensaje = mensaje
        self.status_code = status_code
