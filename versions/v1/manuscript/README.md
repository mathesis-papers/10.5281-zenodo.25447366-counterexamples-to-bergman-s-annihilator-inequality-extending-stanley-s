# Counterexamples to Bergman's annihilator inequality extending Stanley's idealization

Build the note with Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex` twice. The bibliography is embedded in the source. `python3 check_example.py` checks the multiplication table for the 39-dimensional example, the dimensions of the homogeneous layers, and the pairing proving that the relative annihilator is zero. The script uses only the Python standard library; `check-example.txt` gives its expected output.

Lean's `family` proves the parameterized dimensions, vanishing annihilator and unbounded ratio in the monomial coefficient model. The declaration `result` negates the universal inequality. Both appear in [BergmanQuestion23Refutation.lean](https://github.com/the-omega-institute/trureturing/blob/8cdf6d1b0a411ad4cc4ff91bf2db3228ef53fe60/D5/S0/Certificates/Algebra/BergmanQuestion23Refutation.lean). The sharp factor at fixed next-product dimension, the Gorenstein Hilbert-function comparison and the module-length version have written proofs. The finite calculation covers three variables and exponent two in the single-dual example.

Haobo Ma and Wenlin Zhang. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
