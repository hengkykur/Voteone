# VoteOne

A decentralized voting application built with AlgoKit and Algorand smart contracts.

## Features

- 🗳️ Secure voting for two candidates (A and B)
- 📊 Real-time vote counting
- 👑 Owner-controlled vote reset functionality
- 🔒 Built on Algorand blockchain for transparency and security

## Smart Contract Methods

- `vote(candidate)` - Vote for candidate "A" or "B"
- `get_vote_count_a()` - Get total votes for candidate A
- `get_vote_count_b()` - Get total votes for candidate B
- `get_total_votes()` - Get total number of votes cast
- `reset_votes()` - Reset all votes (owner only)

This is your workspace root. A `workspace` in AlgoKit is an orchestrated collection of standalone projects (backends, smart contracts, frontend apps and etc).

## Getting Started

To get started refer to `README.md` files in respective sub-projects in the `projects` directory.

To learn more about algokit, visit [documentation](https://github.com/algorandfoundation/algokit-cli/blob/main/docs/algokit.md).

### GitHub Codespaces

To get started execute:

1. `algokit generate devcontainer` - invoking this command from the root of this repository will create a `devcontainer.json` file with all the configuration needed to run this project in a GitHub codespace. [Run the repository inside a codespace](https://docs.github.com/en/codespaces/getting-started/quickstart) to get started.
2. `algokit init` - invoke this command inside a github codespace to launch an interactive wizard to guide you through the process of creating a new AlgoKit project

Powered by [Copier templates](https://copier.readthedocs.io/en/stable/).
