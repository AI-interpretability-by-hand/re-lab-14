"""14 · Train a sparse autoencoder"""
import json
import math


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def lab14(rng):
    """One hand-sized sparse autoencoder forward pass and gradient check."""
    x = [.8, .2]
    dictionary = [(1, 0), (0, 1), (-1, 0)]
    def forward(bias, top_one=False):
        # TODO f · See README.md for the exercise.
        f = todo("f")
        if top_one:
            k = f.index(max(f))
            f = [v if j == k else 0. for j, v in enumerate(f)]
        recon = [dot(axis, f) for axis in zip(*dictionary)]
        err = .5 * math.dist(recon, x)**2
        return dict(code=f, reconstruction=recon, error=err, loss=err+.05*sum(f))
    b = [-.1]*3
    out = forward(b)
    residual = add(out['reconstruction'], x, -1)
    grad = [(dot(residual, d)+.05) if f > 0 else 0
            for d, f in zip(dictionary, out['code'])]
    eps = 1e-5
    numeric = []
    for i in range(3):
        step = [eps if j == i else 0 for j in range(3)]
        numeric.append((forward(add(b, step))['loss']
                        - forward(add(b, step, -1))['loss'])/(2*eps))
    return dict(full=out, top_one=forward(b, True), gradient=grad,
                gradient_error=math.dist(grad, numeric),
                updated_loss=forward(add(b, grad, -.1))['loss'])


if __name__ == "__main__":
    result = lab14(None)
    print(json.dumps(result, indent=2, allow_nan=False))
