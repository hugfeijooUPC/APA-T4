"""Cuarta tarea de APA 2023: Generación de números aleatorios.

Autor: Hug Feijoo Giralt

Este módulo implementa la generación de números pseudoaleatorios mediante el
algoritmo de generación lineal congruente (LGC):

    x_{n+1} = (a * x_n + c) mod m

Se ofrecen dos implementaciones equivalentes:

    - La clase iterable ``Aleat``, que define ``__next__`` y ``__call__``.
    - La función generadora ``aleat``, que utiliza ``yield`` y ``send``.

Los valores por defecto de ``m``, ``a`` y ``c`` coinciden con los del generador
aleatorio del estándar POSIX.
"""

# Constantes con los valores por defecto (estándar POSIX) y la semilla
# por defecto que indica el enunciado.
_M_POSIX = 2 ** 48
_A_POSIX = 25214903917
_C_POSIX = 11
_X0_DEFECTO = 1212121


class Aleat:
    """Iterador que genera números pseudoaleatorios mediante el algoritmo LGC.

    Cada llamada a ``next()`` devuelve el siguiente término de la secuencia
    ``x_{n+1} = (a * x_n + c) mod m``, con ``0 <= x_n < m``.

    Atributos:
        m  (int): módulo de la secuencia (m > 0).
        a  (int): multiplicador (0 < a < m).
        c  (int): incremento (0 <= c < m).
        x  (int): último valor generado, que servirá de base para el siguiente.

    Métodos:
        __next__():       devuelve el siguiente número aleatorio.
        __iter__():       devuelve el propio objeto (es su propio iterador).
        __call__(x0):     reinicia la secuencia con la nueva semilla ``x0``.

    Pruebas unitarias:

    Comprobación del funcionamiento de Aleat:

    >>> rand = Aleat(m=32, a=9, c=13, x0=11)
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    16
    29
    18
    15

    Comprobación del reinicio de Aleat:

    >>> rand(29)
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    18
    15
    20
    1
    """

    def __init__(self, *, m=_M_POSIX, a=_A_POSIX, c=_C_POSIX, x0=_X0_DEFECTO):
        self.m = m
        self.a = a
        self.c = c
        self.x = x0

    def __iter__(self):
        return self

    def __next__(self):
        self.x = (self.a * self.x + self.c) % self.m
        return self.x

    def __call__(self, x0):
        """Reinicia la secuencia con la semilla ``x0``."""
        self.x = x0


def aleat(*, m=_M_POSIX, a=_A_POSIX, c=_C_POSIX, x0=_X0_DEFECTO):
    """Función generadora de números pseudoaleatorios mediante el algoritmo LGC.

    Produce indefinidamente la secuencia ``x_{n+1} = (a * x_n + c) mod m``,
    con ``0 <= x_n < m``.

    Argumentos (todos *keyword-only*):
        m  (int): módulo de la secuencia. Por defecto, 2**48 (POSIX).
        a  (int): multiplicador. Por defecto, 25214903917 (POSIX).
        c  (int): incremento. Por defecto, 11 (POSIX).
        x0 (int): semilla inicial. Por defecto, 1212121.

    Salida:
        En cada iteración, el siguiente número aleatorio de la secuencia. Si
        se envía un valor al generador mediante ``send``, dicho valor sustituye
        a la semilla y la secuencia se reinicia desde él.

    Pruebas unitarias:

    Comprobación del funcionamiento de aleat():

    >>> rand = aleat(m=64, a=5, c=46, x0=36)
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    34
    24
    38
    44

    Comprobación del reinicio de aleat():

    >>> rand.send(24)
    38
    >>> for _ in range(4):
    ...     print(next(rand))
    ...
    44
    10
    32
    14
    """
    x = x0
    while True:
        x = (a * x + c) % m
        nueva_semilla = yield x
        if nueva_semilla is not None:
            x = nueva_semilla


if __name__ == '__main__':
    import doctest
    doctest.testmod()
