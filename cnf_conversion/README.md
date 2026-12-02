# CNF Conversion Animation

## Planning
- [ ] Show initial First Order Logic formula.
- [ ] Step-by-step transformation:
    1. Eliminate implications.
    2. Move negations inward (NNF).
    3. Standardize variables.
    4. Skolemization.
    5. Eliminate universal quantifiers.
    6. Distribute disjunctions over conjunctions.

## Commands
### Preview (Low Quality)
```bash
manim -pql scene.py MainScene
```

### High Quality Render
```bash
manim -pqh scene.py MainScene
```
