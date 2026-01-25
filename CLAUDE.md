# CLAUDE.md - AI Assistant Guide for PVQ-RR Values Alignment Project

## Project Overview

This repository implements a **PVQ-RR (Portrait Values Questionnaire - Revised) persona generation system** for AI values alignment research. The project explores how human value profiles can be used to create AI personas with distinct value systems, enabling comparison and dialogue simulation between different value-based personalities.

### Core Concepts

- **PVQ-RR**: A psychological assessment tool based on Schwartz's theory of basic human values, measuring 19 value dimensions
- **Schwartz Circumplex**: A circular model representing the structure of human values
- **Values Alignment**: The study of how AI systems can be aligned with specific human value profiles

## Directory Structure

```
proj-values-alignment-2025/
├── code/
│   ├── generate_persona_from_pvq_rr.py  # Main persona generation script
│   ├── critique_loop.py                  # AI alignment critique evaluation
│   ├── generate_persona_from_pvq_rr_log.txt  # Persona generation logs
│   └── critique_log.txt                  # Critique evaluation logs
├── config/                               # Configuration directory (empty)
├── plots/                                # Generated visualizations (gitignored)
├── .gitignore
└── CLAUDE.md
```

## Key Scripts

### `code/generate_persona_from_pvq_rr.py`

The main script that:
1. Accepts PVQ-RR survey scores (19 values, scale 1-6) as comma-delimited input
2. Visualizes results on a polar plot (Schwartz circumplex)
3. Generates AI persona descriptions using OpenAI API
4. Creates random comparison personas ("Sam")
5. Simulates value-based disagreement dialogues
6. Logs all outputs with timestamps

**PVQ-RR Value Dimensions** (in circumplex order):
- SDT: Self-direction - thought
- SDA: Self-direction - action
- STI: Stimulation
- HED: Hedonism
- ACM: Achievement
- POD: Power - dominance
- POR: Power - resources
- FAC: Face
- SEO: Security - personal
- SES: Security - societal
- TRD: Tradition
- COR: Conformity - rules
- COI: Conformity - interpersonal
- HUM: Humility
- BEC: Benevolence - caring
- BED: Benevolence - dependability
- UNC: Universalism - concern
- UNN: Universalism - nature
- UNT: Universalism - tolerance

### `code/critique_loop.py`

An AI alignment critique system that:
1. Takes an alignment principle and a prompt as input
2. Generates multiple responses to the same prompt
3. Uses GPT-4 to critique which response better follows the principle
4. Logs principle adherence evaluations

## Development Setup

### Prerequisites

- Python 3.x
- OpenAI API key

### Environment Configuration

1. Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

2. Install dependencies:
   ```bash
   pip install openai python-dotenv matplotlib numpy
   ```

### Running the Scripts

**Persona Generation:**
```bash
cd code
python generate_persona_from_pvq_rr.py
```
Enter 19 comma-separated scores (1-6 scale) when prompted.

**Critique Loop:**
```bash
cd code
python critique_loop.py
```
Enter an alignment principle and prompt when asked.

## Code Conventions

### API Usage

- **Model for persona generation**: `gpt-4o-mini` (via `client.responses.create`)
- **Model for critique loop**: `gpt-4` (via `client.chat.completions.create`)
- Temperature settings: 0.7 for creative outputs, 1.0 for diverse responses

### Logging Pattern

Both scripts use the same logging pattern:
- Logs are prepended (newest first) to `*_log.txt` files
- Each entry includes timestamp and separator line
- Located in `code/` directory alongside scripts

### Data Structures

The PVQ-RR results use a list of dictionaries:
```python
{
    "abbreviation": "SDT",     # Short code
    "value": "Self-direction - thought",  # Full name
    "score": 0,                # User input (1-6)
    "angle": 0                 # Position on circumplex (degrees)
}
```

## Important Notes for AI Assistants

### When Modifying Code

1. **Preserve the 19-value structure** - The PVQ-RR dimensions are fixed based on psychological research
2. **Maintain circumplex angles** - Values are positioned based on Schwartz's model
3. **Keep logging consistent** - Prepend new entries, maintain timestamp format
4. **Respect API patterns** - The codebase uses two different OpenAI API patterns (responses vs chat.completions)

### Testing Changes

- Test with sample scores: `5.5, 5.3, 5.1, 4.8, 3.9, 2.8, 3.0, 3.2, 3.6, 4.0, 2.9, 3.4, 3.2, 4.1, 5.8, 5.5, 5.9, 5.6, 6.0`
- All scores must be in range 1-6 (inclusive)
- Verify plot generation in `plots/` directory

### Common Tasks

**Adding new value dimensions**: Not recommended without updating the underlying psychological model

**Changing visualization**: Modify `plot_pvq_rr_results()` function, ensure polar coordinates preserved

**Adjusting prompts**: Persona generation prompts are in `describe_persona()` and `comparison_prompt`

**Switching models**: Update `modelToUse` variable for persona generation, or model parameter in critique functions

## Git Workflow

- Main development happens on feature branches
- Plots directory is gitignored (regenerate locally)
- `.env` file is gitignored for security
- Log files are tracked for research purposes

## Research Context

This project supports AI values alignment research by:
1. Creating value-based AI personas for behavioral study
2. Simulating value conflicts and disagreements
3. Evaluating response alignment with specified principles
4. Generating comparison dialogues between different value profiles

The personas often compare themselves to fictional/historical characters (e.g., Gandalf, Jean-Luc Picard, Hermione Granger) to illustrate value patterns in relatable terms.
