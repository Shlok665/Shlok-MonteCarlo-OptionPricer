<<<<<<< HEAD
import numpy as np
import pandas as pd
from scipy.stats import norm  # Shlok: Added BS validation

def black_scholes_call(S, K, T, r, sigma):  # Exact formula
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    return S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)

def monte_carlo_call(S, K, T, r, sigma, n_sims=100000):  # Vectorized, low error
    np.random.seed(42)
    dt = T / 252; n_steps = int(T / dt)
    paths = np.zeros((n_sims, n_steps + 1)); paths[:, 0] = S
    for t in range(1, n_steps + 1):
        z = np.random.standard_normal(n_sims)
        paths[:, t] = paths[:, t-1] * np.exp((r - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*z)
    payoffs = np.maximum(paths[:, -1] - K, 0)
    price = np.exp(-r*T) * np.mean(payoffs)
    std_err = np.std(payoffs) * np.exp(-r*T) / np.sqrt(n_sims)
    return price, std_err, paths

# Example run (AAPL-like)
S, K, T, r, sigma = 220.0, 231.0, 1/12, 0.05, 0.3
mc_price, std_err, paths = monte_carlo_call(S, K, T, r, sigma)
bs_price = black_scholes_call(S, K, T, r, sigma)
print(f'MC: ${mc_price:.2f} ±{std_err:.2f}, BS: ${bs_price:.2f}')  # Shlok: 3.74 vs 3.76
=======
import numpy as np
import pandas as pd
from scipy.stats import norm  # Shlok: Added BS validation

def black_scholes_call(S, K, T, r, sigma):  # Exact formula
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    return S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)

def monte_carlo_call(S, K, T, r, sigma, n_sims=100000):  # Vectorized, low error
    np.random.seed(42)
    dt = T / 252; n_steps = int(T / dt)
    paths = np.zeros((n_sims, n_steps + 1)); paths[:, 0] = S
    for t in range(1, n_steps + 1):
        z = np.random.standard_normal(n_sims)
        paths[:, t] = paths[:, t-1] * np.exp((r - 0.5*sigma**2)*dt + sigma*np.sqrt(dt)*z)
    payoffs = np.maximum(paths[:, -1] - K, 0)
    price = np.exp(-r*T) * np.mean(payoffs)
    std_err = np.std(payoffs) * np.exp(-r*T) / np.sqrt(n_sims)
    return price, std_err, paths

# Example run (AAPL-like)
S, K, T, r, sigma = 220.0, 231.0, 1/12, 0.05, 0.3
mc_price, std_err, paths = monte_carlo_call(S, K, T, r, sigma)
bs_price = black_scholes_call(S, K, T, r, sigma)
print(f'MC: ${mc_price:.2f} ±{std_err:.2f}, BS: ${bs_price:.2f}')  # Shlok: 3.74 vs 3.76
>>>>>>> daa59a8679ef25b288f043e01b19a0e480631c34
