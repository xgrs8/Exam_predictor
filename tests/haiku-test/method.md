# Our method

## Step 1. The chance of each subject, and how often its question is exactly the same as in the lectures

| Subject | Chance, Template 1 | Chance, Template 2 | Exactly the same |
|---|---|---|---|
| Direct integration | 6.4% | 12.4% | 50% |
| Separable | 36.4% | 59.6% | 29% |
| Exact | 4.2% | 8.2% | 50% |
| Integrating factor (IF) | 43.4% | 67.9% | 43% |
| Bernoulli | 15.8% | 29.0% | 33% |
| Partial fractions | 9.2% | 17.6% | 33% |
| Definition (proofs) | 31.3% | 52.8% | 71% |
| Properties (calculations) | 32.2% | 54.1% | 20% |
| Properties (proofs) | 24.2% | 42.5% | 71% |
| Inverse Laplace | 87.8% | 98.5% | 27% |
| Convolution | 48.1% | 73.1% | 67% |
| Solving D.E.s by Laplace | 62.8% | 86.2% | 57% |
| Simultaneous D.E.s | 28.1% | 48.3% | 50% |
| Homogeneous | 23.7% | 41.8% | 50% |
| Undetermined coefficients | 31.0% | 52.3% | 50% |
| D-operator | 52.1% | 77.1% | 50% |
| Basic integration | 0.0% | 0.0% | 0% |

## Step 2. The rules
1. For each place, choose the subject by its chance.
2. If "Exactly the same" is 50% or more, use the exact question. If it is lower, keep the form of the question and change the numbers. Proofs never change.
3. Choose the form with the highest Overall chance. For an exact question, choose the one with the highest Exact chance.
4. The places. Template 1: 1 first order, 3 Laplace (simultaneous belongs here), 1 second order, 1 open (first or second order). Template 2: 3 first order parts, 6 Laplace parts, 3 second order parts, mixed in any way into A and B.
5. The same subject can come at most twice in one paper, but never the same form twice.
6. The size matches the marks: a 10-mark question is a full question. Short ones, like a simple proof, fit only a 5-mark part. One-line questions are too small.
7. Partial fractions and basic integration do not come alone.
8. For a most likely paper, always take the top choice. For a random paper, draw by the chances, and use other forms than in the most likely papers.

## Step 3. The chances of every question
Overall = the chance that a question with this form comes, with any numbers. Exact = the chance that it comes exactly like this. Changed = with other numbers. T1 = Template 1, T2 = Template 2.

| Subject | Question | Form | Overall T1 | Exact T1 | Changed T1 | Overall T2 | Exact T2 | Changed T2 |
|---|---|---|---|---|---|---|---|---|
| Direct integration | eˣ y′ = 4,  y(0) = 3 | y′ = f(x) | 5.3% | 0.5% | 4.8% | 10.4% | 1.1% | 9.3% |
| Direct integration | y′ = x² | y′ = f(x) | 5.3% | 0.5% | 4.8% | 10.4% | 1.1% | 9.3% |
| Direct integration | y′ = x,  y(1) = 2 | y′ = f(x) | 5.3% | 0.5% | 4.8% | 10.4% | 1.1% | 9.3% |
| Direct integration | y′ = 3/(x³ + x),  y(1) = 0 | y′ = f(x) | 5.3% | 0.5% | 4.8% | 10.4% | 1.1% | 9.3% |
| Direct integration | y′ = x² − π cos x,  y(0) = 1 | y′ = f(x) | 5.3% | 0.5% | 4.8% | 10.4% | 1.1% | 9.3% |
| Direct integration | y′ = 7x² + sin x | y′ = f(x) | 5.3% | 0.5% | 4.8% | 10.4% | 1.1% | 9.3% |
| Separable | y′ = x y² | y′ = f(x)·yⁿ | 10.9% | 5.2% | 5.7% | 20.6% | 10.1% | 10.5% |
| Separable | sin x/(1 + y) · y′ = cos x | f(x)/(a + y) · y′ = g(x) | 9.3% | 5.2% | 4.0% | 17.6% | 10.1% | 7.5% |
| Separable | y′ = x²/y²,  y(1) = 2 | y′ = f(x)·yⁿ | 10.9% | 0.2% | 10.6% | 20.6% | 0.5% | 20.1% |
| Separable | y′ = y² + 1,  y(1) = 0 | y′ = y² + a² | 4.3% | 0.2% | 4.0% | 8.4% | 0.5% | 7.9% |
| Separable | y′ = −x/(y e^(x²)),  at (0, 1) | y′ = f(x)·yⁿ | 10.9% | 0.2% | 10.6% | 20.6% | 0.5% | 20.1% |
| Separable | y′ − y(y + 1)/(x(x − 1)) = 0 | y′ = y(y + a)/(x(x + b)) | 4.3% | 0.2% | 4.0% | 8.4% | 0.5% | 7.9% |
| Exact | (2x + 3y)dx + (3x + 4y)dy = 0 | M dx + N dy = 0 | 3.5% | 1.0% | 2.4% | 6.8% | 2.1% | 4.8% |
| Exact | (3x² + 2y)dx + 2x dy = 0 | M dx + N dy = 0 | 3.5% | 1.0% | 2.4% | 6.8% | 2.1% | 4.8% |
| Integrating factor (IF) | cos x · y′ + sin x · y = 1,  y(π) = 2 | cos x · y′ ± sin x · y = ±1 | 5.3% | 1.2% | 4.2% | 10.4% | 2.3% | 8.0% |
| Integrating factor (IF) | y′ + 3y = e^(−3x) | a y′ + b y = f(x) | 9.7% | 1.2% | 8.6% | 18.5% | 2.3% | 16.2% |
| Integrating factor (IF) | y′ + y/x = sin x | x y′ + a y = f(x) | 15.4% | 1.2% | 14.2% | 28.4% | 2.3% | 26.1% |
| Integrating factor (IF) | 2y′ + 4y = 6x²,  y(0) = 6 | a y′ + b y = f(x) | 9.7% | 1.2% | 8.6% | 18.5% | 2.3% | 16.2% |
| Integrating factor (IF) | y′ + y = x,  y(0) = 2 | a y′ + b y = f(x) | 9.7% | 2.3% | 7.4% | 18.5% | 4.6% | 13.9% |
| Integrating factor (IF) | y′ + y = e^(−x),  y(0) = 1 | a y′ + b y = f(x) | 9.7% | 2.3% | 7.4% | 18.5% | 4.6% | 13.9% |
| Integrating factor (IF) | x y′ + 2y = 10x²,  y(1) = 3 | x y′ + a y = f(x) | 15.4% | 2.3% | 13.1% | 28.4% | 4.6% | 23.8% |
| Integrating factor (IF) | x y′ − y = x²,  y(1) = 3 | x y′ + a y = f(x) | 15.4% | 2.3% | 13.1% | 28.4% | 4.6% | 23.8% |
| Integrating factor (IF) | x y′ − 2y = x⁴ sin x | x y′ + a y = f(x) | 15.4% | 2.3% | 13.1% | 28.4% | 4.6% | 23.8% |
| Integrating factor (IF) | x y′ − 2y = x² | x y′ + a y = f(x) | 15.4% | 2.3% | 13.1% | 28.4% | 4.6% | 23.8% |
| Integrating factor (IF) | (x² − 1) y′ + 2xy = x | P(x) y′ + 2axy = x | 5.6% | 0.3% | 5.3% | 10.8% | 0.6% | 10.2% |
| Integrating factor (IF) | y′ = y tan x − sec x,  y(0) = 1 | cos x · y′ ± sin x · y = ±1 | 5.3% | 0.3% | 5.0% | 10.4% | 0.6% | 9.7% |
| Integrating factor (IF) | y′ − 2xy = x | P(x) y′ + 2axy = x | 5.6% | 0.3% | 5.3% | 10.8% | 0.6% | 10.2% |
| Bernoulli | y′ + 2y = 3y² | y′ + P(x)y = Q(x)yⁿ | 12.6% | 5.3% | 7.4% | 23.7% | 10.2% | 13.5% |
| Bernoulli | y′ − (3/(2x))y = 2x y^(−1) | y′ + P(x)y = Q(x)yⁿ | 12.6% | 0.4% | 12.3% | 23.7% | 0.8% | 22.9% |
| Partial fractions | (x + 7)/(x² − x − 6) | (px + q)/((x − a)(x − b)) | 1.3% | 0.2% | 1.1% | 2.5% | 0.4% | 2.1% |
| Partial fractions | (3x + 1)/((x − 1)²(x + 2)) | N(x)/((x − a)²(x − b)) | 1.3% | 0.2% | 1.1% | 2.5% | 0.4% | 2.1% |
| Partial fractions | 5x/((x² + x + 1)(x − 2)) | N(x)/((x² + bx + c)(x − a)) | 1.3% | 0.2% | 1.1% | 2.5% | 0.4% | 2.1% |
| Partial fractions | (8x³ + 13x)/(x² + 2)² | N(x)/(x² + a)² | 0.8% | 0.2% | 0.6% | 1.7% | 0.4% | 1.2% |
| Partial fractions | (3x² + 2x)/(x + 1) | Top degree ≥ bottom degree | 1.5% | 0.2% | 1.3% | 3.0% | 0.4% | 2.5% |
| Partial fractions | (x² + 2x + 1)/(x² + x + 1) | Top degree ≥ bottom degree | 1.5% | 0.2% | 1.3% | 3.0% | 0.4% | 2.5% |
| Partial fractions | (2x − 1)/((x + 2)(x − 3)) | (px + q)/((x − a)(x − b)) | 1.3% | 0.4% | 0.8% | 2.5% | 0.9% | 1.7% |
| Partial fractions | x/((x − 3)²(2x + 1)) | N(x)/((x − a)²(x − b)) | 1.3% | 0.4% | 0.8% | 2.5% | 0.9% | 1.7% |
| Partial fractions | (x² − 3x − 7)/((x² + x + 2)(2x − 1)) | N(x)/((x² + bx + c)(x − a)) | 1.3% | 0.4% | 0.8% | 2.5% | 0.9% | 1.7% |
| Partial fractions | (x⁴ + 2x³ − 2x² + 4x − 1)/(x² + 2x − 3) | Top degree ≥ bottom degree | 1.5% | 0.4% | 1.1% | 3.0% | 0.9% | 2.1% |
| Partial fractions | (x² + 1)/(x(x − 1)³) | N(x)/(x(x − a)³) | 1.2% | 0.2% | 1.0% | 2.4% | 0.5% | 2.0% |
| Definition (proofs) | Prove that L{1} = 1/s | Proof: L{1} | 3.9% | 3.2% | 0.7% | 7.6% | 6.3% | 1.3% |
| Definition (proofs) | Prove that L{t} = 1/s² | Proof: L{t} | 3.9% | 3.2% | 0.7% | 7.6% | 6.3% | 1.3% |
| Definition (proofs) | Prove that L{e^(at)} = 1/(s − a) | Proof: L{e^(±at)} | 4.6% | 3.2% | 1.4% | 9.1% | 6.3% | 2.8% |
| Definition (proofs) | Prove that L{sin at} = a/(s² + a²) | Proof: L{sin at} | 4.3% | 3.2% | 1.1% | 8.4% | 6.3% | 2.1% |
| Definition (proofs) | Prove that L{cos at} = s/(s² + a²) | Proof: L{cos at} | 3.9% | 3.2% | 0.7% | 7.6% | 6.3% | 1.3% |
| Definition (proofs) | Prove that L{sinh at} = a/(s² − a²) | Proof: L{sinh at} | 4.3% | 3.2% | 1.1% | 8.4% | 6.3% | 2.1% |
| Definition (proofs) | Prove that L{cosh at} = s/(s² − a²) | Proof: L{cosh at} | 3.9% | 3.2% | 0.7% | 7.6% | 6.3% | 1.3% |
| Definition (proofs) | Prove that L{e^(−at)} = 1/(s + a) | Proof: L{e^(±at)} | 4.6% | 0.3% | 4.3% | 9.1% | 0.7% | 8.4% |
| Properties | Find L{5eᵗ} | Linearity: L{a f + b g} | 3.6% | 0.5% | 3.1% | 7.1% | 1.0% | 6.2% |
| Properties | Find L{t² + 5t} | Linearity: L{a f + b g} | 3.6% | 0.5% | 3.1% | 7.1% | 1.0% | 6.2% |
| Properties | Prove that L{a f(t) + b g(t)} = a F(s) + b G(s) | Proof: linearity rule | 5.3% | 4.3% | 1.0% | 10.3% | 8.4% | 1.8% |
| Properties | Find L{t³ eᵗ} | Shifting: L{e^(at) f(t)} | 7.1% | 0.5% | 6.6% | 13.7% | 1.0% | 12.7% |
| Properties | Find L{e^(−3t) sin 2t} | Shifting: L{e^(at) f(t)} | 7.1% | 0.5% | 6.6% | 13.7% | 1.0% | 12.7% |
| Properties | Find L{sinh 2t · cos √3t} | Shifting: L{e^(at) f(t)} | 7.1% | 0.5% | 6.6% | 13.7% | 1.0% | 12.7% |
| Properties | Prove that L{e^(at) f(t)} = F(s − a) | Proof: shifting rule | 5.3% | 4.3% | 1.0% | 10.3% | 8.4% | 1.8% |
| Properties | Find L{t sinh 2t} | Multiply by t: L{tⁿ f(t)} | 4.8% | 0.5% | 4.3% | 9.3% | 1.0% | 8.3% |
| Properties | Prove that L{tⁿ f(t)} = (−1)ⁿ F⁽ⁿ⁾(s) | Proof: multiply by tⁿ rule | 5.3% | 4.3% | 1.0% | 10.3% | 8.4% | 1.8% |
| Properties | Find L{sin t / t} | Divide by t: L{f(t)/t} | 4.8% | 0.5% | 4.3% | 9.3% | 1.0% | 8.3% |
| Properties | Prove that L{f(t)/t} = ∫ F(s) ds, from s to ∞ | Proof: divide by t rule | 6.0% | 4.3% | 1.7% | 11.7% | 8.4% | 3.3% |
| Properties | Find L{t e^(4t)} | Shifting: L{e^(at) f(t)} | 7.1% | 1.0% | 6.1% | 13.7% | 2.0% | 11.7% |
| Properties | Find L{e^(−2t) sin 5t} | Shifting: L{e^(at) f(t)} | 7.1% | 1.0% | 6.1% | 13.7% | 2.0% | 11.7% |
| Properties | Find L{2t² e^(−t) cosh t} | Shifting: L{e^(at) f(t)} | 7.1% | 1.0% | 6.1% | 13.7% | 2.0% | 11.7% |
| Properties | Find L{t cosh 2t} | Multiply by t: L{tⁿ f(t)} | 4.8% | 0.3% | 4.5% | 9.3% | 0.6% | 8.7% |
| Properties | Find L{sin 3x / x} | Divide by t: L{f(t)/t} | 4.8% | 0.3% | 4.5% | 9.3% | 0.6% | 8.7% |
| Properties | Find L{∫ sinh 2t} | Integral: L{∫f} | 10.0% | 0.3% | 9.7% | 18.9% | 0.6% | 18.3% |
| Inverse Laplace | L⁻¹{6/s⁴} | Straight from the table | 5.7% | 1.6% | 4.1% | 11.0% | 3.2% | 7.9% |
| Inverse Laplace | L⁻¹{s/(s² + 2)} | Straight from the table | 5.7% | 1.6% | 4.1% | 11.0% | 3.2% | 7.9% |
| Inverse Laplace | L⁻¹{3s/(s² + 5s + 6)} | N(s)/((s − a)(s − b)…), different factors | 9.9% | 1.6% | 8.3% | 18.8% | 3.2% | 15.6% |
| Inverse Laplace | L⁻¹{2s/(s + 1)³} | N(s)/(s − a)³ | 4.1% | 1.6% | 2.5% | 8.0% | 3.2% | 4.8% |
| Inverse Laplace | L{∫₀ᵗ sin 2u du} | Integral: L{∫f} | 10.0% | 1.6% | 8.4% | 18.9% | 3.2% | 15.8% |
| Inverse Laplace | L{∫₀ᵗ u³ du} | Integral: L{∫f} | 10.0% | 1.6% | 8.4% | 18.9% | 3.2% | 15.8% |
| Inverse Laplace | L⁻¹{1/(s(s + 3))} by the integral rule | F(s)/s, integral rule | 4.1% | 1.6% | 2.5% | 8.0% | 3.2% | 4.8% |
| Inverse Laplace | L⁻¹{(s + 1)/(s² − 7s + 6)} | N(s)/((s − a)(s − b)…), different factors | 9.9% | 3.2% | 6.7% | 18.8% | 6.3% | 12.5% |
| Inverse Laplace | L⁻¹{1/(s³ + 3s²)} | N(s)/((s − a)²(s − b)), squared factor | 13.4% | 3.2% | 10.2% | 25.0% | 6.3% | 18.8% |
| Inverse Laplace | L⁻¹{1/(s² − 2s + 9)} | (ps + q)/(s² + bs + c), completing the square | 15.9% | 3.2% | 12.7% | 29.3% | 6.3% | 23.1% |
| Inverse Laplace | L⁻¹{(s + 4)/(s² + 4s + 8)} | (ps + q)/(s² + bs + c), completing the square | 15.9% | 3.2% | 12.7% | 29.3% | 6.3% | 23.1% |
| Inverse Laplace | L⁻¹{(s + 2)/((s + 3)(s + 1)²)} | N(s)/((s − a)²(s − b)), squared factor | 13.4% | 0.3% | 13.1% | 25.0% | 0.7% | 24.4% |
| Inverse Laplace | L⁻¹{(4s + 5)/((s − 1)²(s + 2))} | N(s)/((s − a)²(s − b)), squared factor | 13.4% | 0.3% | 13.1% | 25.0% | 0.7% | 24.4% |
| Inverse Laplace | L⁻¹{(s² + 9s + 6)/(s³ + 4s² + 3s)} | N(s)/((s − a)(s − b)…), different factors | 9.9% | 0.3% | 9.5% | 18.8% | 0.7% | 18.1% |
| Inverse Laplace | L⁻¹{(5s² + 8s − 1)/((s + 3)(s² + 1))} | N(s)/((s − a)(s² + b²)) | 5.1% | 0.3% | 4.7% | 9.9% | 0.7% | 9.2% |
| Inverse Laplace | L⁻¹{(3s + 1)/((s − 1)²(s + 2))} | N(s)/((s − a)²(s − b)), squared factor | 13.4% | 0.3% | 13.1% | 25.0% | 0.7% | 24.4% |
| Inverse Laplace | L⁻¹{(5s − 25)/(2s² − 4s + 12)} | (ps + q)/(s² + bs + c), completing the square | 15.9% | 0.3% | 15.6% | 29.3% | 0.7% | 28.7% |
| Inverse Laplace | L⁻¹{2s/(s² + 1)²} | 2as/(s² + a²)² | 5.1% | 0.3% | 4.7% | 9.9% | 0.7% | 9.2% |
| Convolution | L⁻¹{1/(s²(s² + 1))} by convolution | 1/(s²(s² + a²)) | 20.1% | 16.0% | 4.1% | 36.2% | 29.5% | 6.7% |
| Convolution | L⁻¹{1/(s(s + 3))} by convolution | 1/(s(s + a)) | 19.3% | 16.0% | 3.3% | 34.9% | 29.5% | 5.4% |
| Convolution | L⁻¹{1/(s² + 1)²} by convolution | 1/(s² + a²)² | 3.9% | 0.6% | 3.3% | 7.7% | 1.2% | 6.5% |
| Solving D.E.s by Laplace | y″ + 3y′ − 4y = t²,  y(0) = 1, y′(0) = −1 | y″ + by′ + cy = power of t (with or without e^(kt)) | 9.8% | 5.1% | 4.7% | 18.7% | 10.0% | 8.7% |
| Solving D.E.s by Laplace | y″ − 2y′ + 4y = 0,  y(0) = 1, y′(0) = 2 | y″ + by′ + cy = 0 | 9.8% | 5.1% | 4.7% | 18.7% | 10.0% | 8.7% |
| Solving D.E.s by Laplace | y″ + 3y′ + 2y = eᵗ,  y(0) = 1, y′(0) = 0 | y″ + by′ + cy = e^(kt) | 20.8% | 5.1% | 15.6% | 37.2% | 10.0% | 27.2% |
| Solving D.E.s by Laplace | y″ − 5y′ + 6y = e^(3t),  y(0) = 0, y′(0) = −2 | y″ + by′ + cy = e^(kt) | 20.8% | 10.3% | 10.5% | 37.2% | 19.5% | 17.8% |
| Solving D.E.s by Laplace | y′ − 5y = 0,  y(π) = 2 | y′ + ay = 0 | 14.4% | 10.3% | 4.2% | 26.8% | 19.5% | 7.3% |
| Solving D.E.s by Laplace | y″ + 5y′ + 6y = 0,  y(0) = 0, y′(0) = 1 | y″ + by′ + cy = 0 | 9.8% | 0.5% | 9.3% | 18.7% | 1.0% | 17.7% |
| Solving D.E.s by Laplace | y″ − 3y′ + 2y = 4t + e^(3t),  y(0) = 1, y′(0) = −1 | y″ + by′ + cy = power of t (with or without e^(kt)) | 9.8% | 0.5% | 9.3% | 18.7% | 1.0% | 17.7% |
| Simultaneous D.E.s | x′ − 2y = cos 2t,  y′ + 2x = sin 2t,  x(0) = 1, y(0) = 0 | x′ + ay = f(t),  y′ + bx = g(t) | 23.4% | 3.5% | 19.9% | 41.4% | 6.9% | 34.5% |
| Simultaneous D.E.s | y′ − x = eᵗ,  x′ + y = e^(−t),  x(0) = 0, y(0) = 0 | x′ + ay = f(t),  y′ + bx = g(t) | 23.4% | 3.5% | 19.9% | 41.4% | 6.9% | 34.5% |
| Simultaneous D.E.s | y′ + z = t,  z′ + 4y = 0,  y(0) = 1, z(0) = −1 | x′ + ay = f(t),  y′ + bx = g(t) | 23.4% | 7.0% | 16.4% | 41.4% | 13.6% | 27.8% |
| Homogeneous | 2y″ + 5y′ − 3y = 0 | ay″ + by′ + cy = 0, two real roots | 6.6% | 4.0% | 2.6% | 12.7% | 7.7% | 5.0% |
| Homogeneous | y″ − 6y′ + 9y = 0 | ay″ + by′ + cy = 0, equal roots | 6.6% | 4.0% | 2.6% | 12.7% | 7.7% | 5.0% |
| Homogeneous | y″ + y′ + y = 0 | ay″ + by′ + cy = 0, complex roots | 6.6% | 4.0% | 2.6% | 12.7% | 7.7% | 5.0% |
| Undetermined coefficients | y″ − 5y′ + 6y = 24 | ay″ + by′ + cy = constant | 4.1% | 1.5% | 2.6% | 8.1% | 3.1% | 5.0% |
| Undetermined coefficients | y″ + 14y′ + 49y = 4e^(5x) | ay″ + by′ + cy = k e^(mx) | 7.2% | 1.5% | 5.7% | 13.9% | 3.1% | 10.9% |
| Undetermined coefficients | y″ − 5y′ + 6y = x² | ay″ + by′ + cy = power of x | 8.8% | 3.1% | 5.7% | 16.8% | 6.1% | 10.7% |
| Undetermined coefficients | y″ − 5y′ + 6y = 2 sin 4x | ay″ + by′ + cy = k sin mx | 5.7% | 3.1% | 2.6% | 11.0% | 6.1% | 4.9% |
| Undetermined coefficients | y″ + 6y′ + 9y = 2e^(2x) | ay″ + by′ + cy = k e^(mx) | 7.2% | 3.1% | 4.1% | 13.9% | 6.1% | 7.8% |
| Undetermined coefficients | y″ − 2y′ + 5y = 5x + 3 | ay″ + by′ + cy = power of x | 8.8% | 3.1% | 5.7% | 16.8% | 6.1% | 10.7% |
| D-operator | (D + D²){e^(ax)} | F(D){e^(ax)} | 7.5% | 2.0% | 5.5% | 14.4% | 4.0% | 10.4% |
| D-operator | (D² + 2D − 3){e^(ax)} | F(D){e^(ax)} | 7.5% | 2.0% | 5.5% | 14.4% | 4.0% | 10.4% |
| D-operator | (D² + D + 5){e^(ax) V} | F(D){e^(ax) V} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | (D + 4){e^(3x) x²} | F(D){e^(ax) V} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | (D² + 2D − 3){e^(2x) sin x} | F(D){e^(ax) V} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | 1/(D² − 8D + 16){e^(4x) x²} | F(D){e^(ax) V} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | (D² + 5){sin 4x} | F(D²){sin ax or cos ax} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | 1/(D² − 3){cos 2x} | F(D²){sin ax or cos ax} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | 1/(D² + 4){sin 3x + cos 3x} | F(D²){sin ax or cos ax} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | (2D² − 1){sin x} | F(D²){sin ax or cos ax} | 11.5% | 2.0% | 9.5% | 21.7% | 4.0% | 17.7% |
| D-operator | y″ + 4y′ + 3y = e^(2x) | ay″ + by′ + cy = e^(mx) | 7.5% | 2.0% | 5.5% | 14.4% | 4.0% | 10.4% |
| D-operator | y″ + 6y′ + 9y = e^(2x) | ay″ + by′ + cy = e^(mx) | 7.5% | 2.0% | 5.5% | 14.4% | 4.0% | 10.4% |
| D-operator | y″ + 3y′ + 2y = sin 2x | ay″ + by′ + cy = sin mx | 5.5% | 2.0% | 3.5% | 10.7% | 4.0% | 6.7% |
| Basic integration | ∫ sin²x dx | ∫ sin² or cos² | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |

---

<sub>This work was done by Ridha. It is under the [MIT License](../../LICENSE), for all use cases.</sub>
