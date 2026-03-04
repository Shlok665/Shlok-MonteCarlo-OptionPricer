<<<<<<< HEAD
import streamlit as st
from enhanced_mc_pricer import monte_carlo_call, black_scholes_call
import matplotlib.pyplot as plt
import numpy as np

st.title('🚀 Shlok\'s Monte Carlo Option Pricer')
S = st.number_input('Stock Price', 100.0)
K = st.number_input('Strike', S*1.05)
T = st.slider('Months', 1, 12)/12
r, sigma, n_sims = st.slider('Rate %', 1, 10)/100, st.slider('Vol %', 10, 50)/100, st.slider('Sims (k)', 10, 500)*1000

if st.button('Price It!'):
    mc, err, paths = monte_carlo_call(S, K, T, r, sigma, n_sims)
    bs = black_scholes_call(S, K, T, r, sigma)
    st.metric('MC Price', f'${mc:.2f}', f'±{err:.2f}')
    st.metric('Black-Scholes', f'${bs:.2f}')
    
    fig, (ax1, ax2) = plt.subplots(1,2, figsize=(12,5))
    ax1.plot(paths[:500].T); ax1.axhline(K, ls='--', c='r'); ax1.set_title('Paths')
    conv_sims = np.logspace(3,5,10).astype(int); convs=[]
    for n in conv_sims: convs.append(monte_carlo_call(S,K,T,r,sigma,n)[0])
    ax2.semilogx(conv_sims, convs, 'o-'); ax2.axhline(bs, ls='--', c='r'); ax2.set_title('Convergence')
    st.pyplot(fig)
=======
import streamlit as st
from enhanced_mc_pricer import monte_carlo_call, black_scholes_call
import matplotlib.pyplot as plt
import numpy as np

st.title('🚀 Shlok\'s Monte Carlo Option Pricer')
S = st.number_input('Stock Price', 100.0)
K = st.number_input('Strike', S*1.05)
T = st.slider('Months', 1, 12)/12
r, sigma, n_sims = st.slider('Rate %', 1, 10)/100, st.slider('Vol %', 10, 50)/100, st.slider('Sims (k)', 10, 500)*1000

if st.button('Price It!'):
    mc, err, paths = monte_carlo_call(S, K, T, r, sigma, n_sims)
    bs = black_scholes_call(S, K, T, r, sigma)
    st.metric('MC Price', f'${mc:.2f}', f'±{err:.2f}')
    st.metric('Black-Scholes', f'${bs:.2f}')
    
    fig, (ax1, ax2) = plt.subplots(1,2, figsize=(12,5))
    ax1.plot(paths[:500].T); ax1.axhline(K, ls='--', c='r'); ax1.set_title('Paths')
    conv_sims = np.logspace(3,5,10).astype(int); convs=[]
    for n in conv_sims: convs.append(monte_carlo_call(S,K,T,r,sigma,n)[0])
    ax2.semilogx(conv_sims, convs, 'o-'); ax2.axhline(bs, ls='--', c='r'); ax2.set_title('Convergence')
    st.pyplot(fig)
>>>>>>> daa59a8679ef25b288f043e01b19a0e480631c34
