# Helius Solutions Engineer — Application Answers

## What is your web3 experience, if any?

Most of my building over the last two years has been on Solana. I write Anchor programs in Rust and have shipped several. zkSettle is a stablecoin compliance layer with a Token-2022 Transfer Hook that verifies Groth16 proofs on-chain via the alt_bn128 syscalls (under 200K CU), backed by an off-chain indexer built on Helius webhooks that pins attestations to Arweave. Pattpay is a subscription payment gateway using delegate-authority PDAs over SPL Token and Token-2022, with ~400ms finality and sub-cent fees. I also built a streaming-donation platform for Twitch and Kick with on-chain SOL and SPL transfers.

On the EVM side I work in Solidity with Foundry and Hardhat, and I've gone deep on ZK tooling (halo2, arkworks, Circom, Noir), including a dark-pool DEX with client-side proof generation in Rust and WASM to cut MEV exposure.

Beyond building, I'm a Web3 mentor at Borderless Coding, where I've run 20+ workshops and mentored 60+ engineers on smart contract development across Ethereum and Solana. I also contribute Rust to Sway, the smart contract language for the Fuel blockchain.
