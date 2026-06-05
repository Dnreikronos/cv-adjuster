# Injective Labs Protocol Engineer: Application Answers

## Do you have experience with order matching engines, trading systems, or financial market infrastructure?

**Yes.**

## If yes, please name the project(s). If no, write N/A.

DarkPool-Exchange, a dark pool DEX I built with an on-chain order matching engine. Orders stay encrypted until settlement and the engine clears them in periodic batch auctions, one clearing price per round, which keeps order size and price hidden until the round closes and cuts front-running and MEV. I wrote the matching and proof layer in Rust (halo2/arkworks circuits, a proof aggregator, integration with the Solidity verifier and settlement contract). github.com/Dnreikronos/DarkPool-Exchange

Two others touch this space: Pattpay, a Solana payment gateway with a recurring subscription charging pipeline, and my current work at RD Saúde, where I maintain the Golang invoicing infrastructure that processes 140M+ financial transactions a month.

## If you could invent a holiday, what would it be called and how would people celebrate it?

I would call it Sobremesa Day, after the Portuguese word for the time you spend still sitting at the table after the food is gone. In Brazil that stretch is sometimes the best part of the meal, and most of the time we rush through it or skip it.

So the rule of the holiday is simple: you eat lunch with people and then you are not allowed to get up. No phones, no "I should get going," no dishes yet. You stay at the table for as long as the conversation lasts. That is the whole celebration. The food is just the excuse to get everyone sitting down.

## Why do you want to work at Injective Labs?

I have been building a smaller version of what Injective ships, on the side. DarkPool-Exchange is my own on-chain order matching engine with batch auctions and MEV protection, and it showed me how quickly the matcher and settlement get hard once they actually live on-chain. Injective is one of the few teams where that is the real job instead of a weekend project: a fully on-chain order book, a trade execution coordinator, DeFi modules people actually trade on.

The stack lines up with what I already do. I have spent six years in production Go across two large codebases, most of it concurrency and performance work, which is the part of protocol engineering I enjoy most. I would rather solve order matching and chain performance where real volume runs through it than keep doing it in hackathon repos.
