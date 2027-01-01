# Week 4 Day 4: Hypothesis Testing Report

## 1. Hypotheses Formulated
1. **Customer Support Response Time (One-Sample, Two-Tailed)**
   - **H₀:** Average response time is equal to 15 minutes ($\mu = 15$).
   - **H₁:** Average response time is different from 15 minutes ($\mu \neq 15$).

2. **Website Checkout Redesign A/B Test (Two-Sample, Two-Tailed)**
   - **H₀:** No difference in AOV between old and new checkout ($\mu_A = \mu_B$).
   - **H₁:** AOV differs between old and new checkout ($\mu_A \neq \mu_B$).

3. **Employee Sales Training (Two-Sample, One-Tailed)**
   - **H₀:** Trained employees' sales $\le$ untrained employees' sales.
   - **H₁:** Trained employees' sales $>$ untrained employees' sales.

## 2. Test Results & Interpretation
- **Significance Level ($\alpha$):** 0.05
- **Support Time Test:** Mean = `[fill]` min, t = `[fill]`, p = `[fill]`, 95% CI = `([fill], [fill])`.
- **Checkout A/B Test:** Diff = `[fill]`, t = `[fill]`, p = `[fill]`, 95% CI = `([fill], [fill])`.
- **Training Sales Test:** t = `[fill]`, p = `[fill]`.

## 3. Type I vs. Type II Errors (Business Consequences)
- **Type I Error (False Positive):** Rejecting $H_0$ when it is actually true (e.g., rolling out the new checkout page thinking it increases AOV when the lift was just random chance), leading to **wasted engineering and rollout costs**.
- **Type II Error (False Negative):** Failing to reject $H_0$ when it is actually false (e.g., scrapping a profitable checkout redesign due to small sample size), leading to **missed revenue / opportunity cost**.