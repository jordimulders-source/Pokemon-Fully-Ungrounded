"""Frame 2 zoals de in-game iconen (Tranquill, Pikachu, Bulbasaur; Jordi 29 nov: "zoals tranquill").
Het lijf zakt 1 px; de onderste VOET rijen (voeten/klauwen) blijven staan; de rij direct boven de voeten valt weg.
Vroeger bleef alleen de allerlaatste rij staan, waardoor de klauwrij verdween (test H, h_ijk2)."""
import numpy as np
VOET = 4
def maak(f1, voet=VOET):
    ys = np.nonzero(f1.any(1))[0]; top, bot = ys.min(), ys.max()
    k = bot - voet + 1                     # eerste voetrij
    f2 = np.zeros_like(f1)
    f2[top+1:k] = f1[top:k-1]              # lijf 1 px omlaag; rij k-1 valt weg
    f2[k:] = f1[k:]                         # voeten blijven
    return f2
