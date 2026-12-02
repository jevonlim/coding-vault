Start Date: 2026-11-16

---
## ==🔵Set Starting Point of Randomness==
```python
np.random.seed(0)
print(np.random.rand(3))

np.random.seed(0)
print(np.random.rand(3)) # same number again
```

---
## ==🔵Uniform Randomness==

```python
import numpy as np
rng = np.random.default_rng(0)
x = rng.uniform(0, 2 * np.pi, size=30) # (low, high, number of data)
```

---
## ==🔵`Numpy` Functions Related to Degrees==

```python
import numpy as np

np.deg2rad(x)
np.sin(x)
```

---
## ==🔵Adding Noise to Data==

	Real noise is usually bell-shaped, noise is centered at 0, and the noise must be small in compared to data
	
```python
data = data + rng.normal(0,0.2,size=30)
```

---
## Fit Data to Line by `np.polyfit`
```python
np.polyfit(x, y, dergree)
```