import streamlit as st
from datetime import datetime
import re


def calculate_math(user_input: str) -> tuple[bool, str]:
    """Parse and calculate simple mathematical expressions."""
    text = user_input.strip()
    pattern = r"^\s*(-?\d+(?:\.\d+)?)\s*([+\-*/%])\s*(-?\d+(?:\.\d+)?)\s*$"
    m = re.match(pattern, text)
    if not m:
        return False, ""
    
    try:
        a = float(m.group(1))
        op = m.group(2)
        b = float(m.group(3))
        
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        elif op == "/":
            if b == 0:
                return True, "❌ Error: Division by zero"
            res = a / b
        elif op == "%":
            if b == 0:
                return True, "❌ Error: Remainder by zero"
            res = a % b
        else:
            return False, ""
        
        if res == int(res):
            res = int(res)
        else:
            res = round(res, 6)
        
        return True, f"🧮 Result: {a} {op} {b} = {res}"
    except Exception as e:
        return True, f"❌ Calculation error: {e}"


def extract_user_name(user_input: str) -> str:
    """Extract user name from common phrases."""
    text = user_input.strip()
    patterns = [
        r"\bmy name is\s+([A-Za-z][A-Za-z\s'-]{0,49})",
        r"\bcall me\s+([A-Za-z][A-Za-z\s'-]{0,49})",
        r"\bi(?:'m| am)\s+([A-Za-z][A-Za-z\s'-]{0,49})",
        r"\bthis is\s+([A-Za-z][A-Za-z\s'-]{0,49})",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            name = m.group(1).strip()
            name = re.sub(r"[^\w\s'-]", "", name)
            return " ".join(p.capitalize() for p in name.split())
    return ""


def create_personalized_schedule(user_input: str, user_name: str = "") -> str:
    """Parse activities and hours, generate personalized schedule."""
    pattern = r"(\w+(?:\s+\w+)?)\s*\(?([0-9]+)\s*(?:hours?|hrs?)\)?"
    matches = re.findall(pattern, user_input, re.IGNORECASE)
    if not matches:
        return "❌ Could not parse activities. Try: 'Study 3 hours, Sleep 8 hours'"
    
    total = 0
    lines = []
    for act, hrs in matches:
        h = int(hrs)
        total += h
        lines.append(f"- {act.title()}: {h}h")
    
    if total > 24:
        return f"⚠️ Total {total}h exceeds 24 hours. Please adjust."
    
    free = 24 - total
    header = f"{user_name}'s Daily Schedule\n" if user_name else "Daily Schedule\n"
    return header + "\n".join(lines) + f"\nFree time: {free}h"


def build_schedule_response(user_input: str, user_name: str = "") -> tuple[bool, str]:
    """Detect schedule intent and respond."""
    text = user_input.lower()
    if any(k in text for k in ("schedule", "plan", "timetable", "routine", "my day")):
        if re.search(r"\d+\s*(hours?|hrs?)", text):
            return True, create_personalized_schedule(user_input, user_name)
        prompt = "I can help build a schedule. Tell me activities with hours, e.g. 'Study 3 hours, Sleep 8 hours'."
        return True, prompt
    return False, ""


def detect_topic_from_keywords(user_input: str) -> str:
    """Detect topic from keywords in user input. Returns topic name or None."""
    text = user_input.lower()
    
    # Topic keyword mappings
    topic_keywords = {
        "AI": r"\b(ai|artificial intelligence|neural network|deep learning|machine learning|transformer|llm|gpt|bert|attention mechanism|backpropagation|gradient descent|reinforcement learning|gan|vae|nlp|computer vision|generative|embedding|tokenization)\b",
        "History": r"\b(history|historian|ancient|medieval|renaissance|era|empire|civilization|war|revolution|historical|dynasty|conquest|epoch|historical events|world war|cold war)\b",
        "Chemistry": r"\b(chemistry|chemical|reaction|molecule|atom|bond|element|periodic|catalyst|compound|salt|acid|base|organic|inorganic|kinetics|thermodynamic|equilibrium|electron|valence|ph)\b",
        "Physics": r"\b(physics|quantum|relativity|mechanics|force|energy|kinetic|potential|wave|electromagnetic|gravity|friction|momentum|acceleration|velocity|thermodynamics|entropy|radiation|optics)\b",
        "Math": r"\b(math|mathematics|calculus|algebra|geometry|equation|derivative|integral|matrix|vector|proof|theorem|probability|statistics|function|limit|sequence|series|number theory|combinatorics)\b",
        "Python": r"\b(python|django|flask|numpy|pandas|pytorch|tensorflow|decorator|lambda|asyncio|class|inheritance|polymorphism|list comprehension|pip|virtual environment|bytecode)\b",
        "Programming Languages": r"\b(programming|language|c\+\+|java|javascript|rust|go|kotlin|swift|ruby|php|code|compile|syntax|interpreter|compiler|variable|function|scope|inheritance|polymorphism)\b",
        "Songs": r"\b(song|kannada|english|hindi|music|singer|artist|lyrics|melody|tune|compositions|movies|cinema|bollywood|tollywood|sandalwood|kollywood)\b",
    }
    
    for topic, pattern in topic_keywords.items():
        if re.search(pattern, text):
            return topic
    
    return None


def knowledgeable_responder(user_input: str, topic: str, system_prompt: str, user_name: str = "") -> str:
    """Provide comprehensive, knowledgeable responses based on topic expertise without API."""
    text = user_input.lower()
    
    # Try basic responder first for universal questions
    basic_resp = local_responder(user_input, user_name)
    if basic_resp != "I can help with math, schedules, or general questions. how can i help you today?":
        return basic_resp
    
    # Topic-specific comprehensive responses with extensive information
    if topic == "AI":
        if any(k in text for k in ["neural", "network", "deep learning", "machine learning", "learning", "train"]):
            return f"""🤖 **AI & Machine Learning - Neural Networks & Deep Learning**

**Neural Networks Fundamentals:**
- Mathematical models inspired by biological neurons
- Artificial neuron: y = activation(Σ(w_i * x_i) + b)
- Layers: Input → Hidden (multiple) → Output
- Weights & biases: Learnable parameters adjusted during training
- Activation functions: ReLU, Sigmoid, Tanh introduce non-linearity
- Forward propagation: Computing output from inputs
- Backpropagation: Computing gradients to update weights

**Deep Learning Architecture:**
- Depth: Multiple hidden layers extract hierarchical features
- Feature learning: Each layer learns abstractions from previous layer
- Universal approximation: Deep networks can model any continuous function

**Training Process:**
- Loss function: Measures prediction error (MSE, Cross-entropy)
- Gradient descent: Update weights in direction of steepest descent
- Variants: SGD, Momentum, Adam optimizer (adaptive learning rates)
- Batch normalization: Normalize layer inputs, accelerate training
- Regularization: Dropout, L1/L2 prevent overfitting
- Early stopping: Stop training when validation loss plateaus

**Key Architectures:**
- **CNNs** (Convolutional): Convolutional filters extract spatial features (images)
- **RNNs** (Recurrent): Hidden state preserves temporal context (sequences)
- **LSTMs** (Long Short-Term Memory): Gate mechanisms solve vanishing gradient
- **Transformers**: Attention mechanisms, no recurrence, parallelizable
- **GANs** (Generative): Generator creates data, Discriminator judges
- **VAEs** (Variational Autoencoders): Latent variable models, sampling
- **Vision Transformers**: Apply transformer architecture to images

**Training Challenges & Solutions:**
- Vanishing/exploding gradients → Normalization, skip connections
- Overfitting → Dropout, regularization, data augmentation
- Class imbalance → Weighted loss, resampling
- Convergence speed → Learning rate scheduling, optimizers

**Your Question:** {user_input}"""
        elif any(k in text for k in ["transformer", "attention", "bert", "gpt", "llm", "language model"]):
            return f"""🤖 **Transformers & Large Language Models (LLMs)**

**Transformer Architecture (Vaswani et al., 2017):**
- Self-Attention: Mechanism allowing tokens to attend to all other tokens
- Multi-Head Attention: h parallel attention heads (8-12 typical)
  - Queries (Q), Keys (K), Values (V) are projections of input
  - Attention(Q,K,V) = softmax(QK^T/√d_k)V
  - Allows model to focus on different aspects simultaneously
- Positional Encoding: Since transformers ignore order, add position info
  - PE(pos, 2i) = sin(pos/10000^(2i/d_model))
  - PE(pos, 2i+1) = cos(pos/10000^(2i/d_model))
- Feed-Forward Networks: Dense layerswith ReLU between attention
  - FFN(x) = max(0, xW_1 + b_1)W_2 + b_2
- Layer Normalization: Applied before and after each sub-layer
- Residual connections: x + Sublayer(x) ensures gradient flow

**Pre-trained Models:**
- **BERT** (2018): Bidirectional encoder, masked language modeling
  - Contextual representations for downstream tasks
  - Fine-tuning on GLUE, SQuAD, sentiment analysis
- **GPT** (2018-2023): Generative pre-trained transformer, autoregressive
  - Next token prediction: P(t_i | t)
  - GPT-3: 175B parameters, few-shot learning capability
  - GPT-4: Multimodal, improved reasoning, alignment
- **T5** (2019): Text-to-text framework, unified architecture
- **Recent**: LLaMA, PaLM, Claude, competitive open/closed models

**Advanced Techniques:**
- **Prompt Engineering**: Crafting inputs for desired outputs
  - Few-shot learning: Provide examples, model generalizes
  - Chain-of-thought: Ask model to reason step-by-step
  - In-context learning: Models learn from context without updates
- **Fine-tuning Methods**:
  - Full fine-tuning: Train all parameters (computationally expensive)
  - Parameter-Efficient Fine-Tuning (PEFT):
    - LoRA (Low-Rank Adaptation): Add small trainable matrices
    - QLoRA: Quantized LoRA, fits on consumer GPUs
    - Adapter modules: Small bottleneck layers
- **RLHF** (Reinforcement Learning from Human Feedback):
  - Train reward model on human preference labels
  - Use PPO to align language model with reward model
  - Enables safety, helpfulness improvements

**Scaling Laws & Capabilities:**
- Compute budget → Model size, data size, training steps
- Chinchilla optimal: Compute split equally between model & data
- Emergent abilities: Models suddenly show surprising capabilities (in-context learning, chain-of-thought)
- Token prediction loss correlates with downstream performance

**Your Question:** {user_input}"""
        else:
            return f"""🤖 **Artificial Intelligence & Machine Learning Expert**

**Core Domains:**
- **Neural Networks**: Architectures, training, optimization algorithms
- **Deep Learning**: Multi-layer networks, representation learning
- **Transformers**: Attention mechanisms, pre-training, fine-tuning
- **Generative AI**: GANs, VAEs, Diffusion models, autoregressive models
- **NLP**: Language understanding, generation, translation, embeddings
- **Computer Vision**: Image classification, detection, segmentation
- **Reinforcement Learning**: Agents, rewards, value/policy learning
- **Large Language Models**: Architecture, training, scaling, alignment

**Technical Foundations:**
- Linear algebra: Matrices, eigenvalues for neural computation
- Calculus: Backpropagation, gradient descent derivations
- Probability: Bayes theorem, distributions, maximum likelihood
- Optimization: Convexity, constraints, gradient methods
- Information Theory: Entropy, KL divergence, mutual information

**Practical Aspects:**
- Data: Quality, quantity, cleaning, augmentation, labeling
- Hyperparameters: Learning rates, batch sizes, architectures
- Model selection: Cross-validation, benchmark datasets
- Computational: GPU/TPU utilization, distributed training
- Profiling: Memory, inference speed, latency optimization

**Recent Advances:**
- Vision-Language models: CLIP, Flamingo, GPT-4V
- Multimodal learning: Text + image + audio + video
- Few-shot/zero-shot: Learning from minimal examples
- Prompt engineering: No fine-tuning needed
- Constitutional AI: Rule-based alignment approach

**Your Question:** {user_input}"""
    
    elif topic == "History":
        return f"""📚 **History - Comprehensive Expert Analysis**

**Major Historical Periods & Topics:**
1. **Ancient World** (3000 BCE - 500 CE):
   - Egyptian (Old/Middle/New Kingdoms, pyramid building, pharaohs)
   - Mesopotamian (Sumerian, Akkadian, Babylonian, Assyrian empires)
   - Classical Greece (City-states, philosophy, democracy, Alexander)
   - Roman (Republic/Empire, law, infrastructure, Christianity)
   - Indus Valley, Shang/Zhou China, early India

2. **Medieval Period** (500 - 1500 CE):
   - European feudalism, knights, Black Death
   - Islamic Golden Age, caliphates, scholarship
   - Byzantine Empire, Orthodox Christianity
   - Medieval Japan, Mongol Empire (Genghis Khan, Kublai Khan)

3. **Renaissance & Enlightenment** (1300 - 1800):
   - Humanism, rediscovery of classical texts
   - Scientific Revolution: Copernicus, Galileo, Newton
   - Enlightenment: Descartes, Locke, Voltaire, Rousseau
   - Political philosophy: Social contract, rights

4. **Age of Exploration & Colonialism** (1400 - 1800):
   - European expansion: Columbus, Da Gama, Magellan
   - Imperialism: Control of Americas, Africa, Asia
   - Columbian Exchange: Crops, animals, diseases, people
   - Slave trade consequences and moral arguments

5. **Industrial Revolution** (1760 - 1840):
   - Mechanization: Steam engine, textile industry, railways
   - Factory system, urbanization, labor movements
   - Economic transformation, class formation
   - Environmental changes, resource extraction

6. **19th Century: Nationalism & Imperialism** (1800-1900):
   - Latin American independence
   - Unification: Italy, Germany (Bismarck)
   - Nationalism, ethnic tensions
   - Peak imperialism, colonization of Africa
   - Slavery abolition movements worldwide

7. **20th Century: Wars & Ideologies** (1900-2000):
   - WWI (1914-1918): Trench warfare, new weapons, millions killed
   - Russian Revolution: Communism, Soviet Union formation
   - WWII (1939-1945): Holocaust, atomic weapons, superpowers
   - Cold War (1947-1991): Capitalism vs Communism, proxy wars
   - Decolonization: Independence movements, global realignment
   - Civil Rights: Women, racial, LGBTQ+ movements

8. **Contemporary Era** (2000-present):
   - Globalization, internet, information age
   - Terrorism, war on terror, Iraq/Afghanistan
   - Climate change, environmental awareness
   - Rise of China, emerging markets
   - COVID-19 pandemic, social polarization

**Historical Analysis Framework:**
- **Chronology**: Timeline, predecessors, consequences, periodization
- **Causation**: Multiple causes (not single), complexity, avoiding oversimplification
- **Perspectives**: Political, economic, social, cultural, military, technological
- **Primary Sources**: Documents, artifacts, contemporary accounts
- **Historiography**: How interpretations evolve, competing narratives
- **Comparative**: Similarities/differences across civilizations
- **Long-term effects**: How events shape future generations
- **Counterarguments**: Alternative interpretations scholars debate

**Key Themes:**
- Power: Political governance evolution, monarchy to democracy
- Economy: Trade systems, agriculture, industry, capitalism
- Society: Class systems, inequality, social movements
- Culture: Art, literature, philosophy, religion
- Technology: Tools, innovations, impacts on society
- Environment: Climate, resources, ecological impacts
- Conflict: Wars, revolutions, causes, consequences
- Justice: Human rights, ethics, atrocities

**Your Question:** {user_input}"""
    
    elif topic == "Chemistry":
        return f"""🧪 **Chemistry - Comprehensive Expert Knowledge**

**Atomic Structure & Bonding:**
- **Atomic Structure**: Protons (nucleus, +), neutrons (nucleus, 0), electrons (orbitals, -)
- **Electron Configuration**: 1s² 2s² 2p⁶ 3s² 3p¹ follows Aufbau principle
- **Valence Electrons**: Outermost electrons determine chemical properties
- **Periodic Trends**: Across period: radius ↓, electronegativity ↑; down group: radius ↑
- **Photons & Energy**: E = hf = hc/λ, energy level transitions

**Bonding Types:**
- **Ionic Bonds**: Electron transfer (Na→Cl⁻), strong electrostatic
- **Covalent Bonds**: Electron sharing (H-H, C=C), molecular orbitals
  - Polar: Different electronegativity (H-F)
  - Nonpolar: Same atoms (H-H, Cl-Cl)
- **Metallic Bonds**: Sea of electrons, conductivity, malleability
- **Hydrogen Bonds**: H attached to N/O/F, 5-10 kcal/mol
- **Van der Waals/London Forces**: Temporary dipole interactions

**Thermodynamics:**
- **Enthalpy ΔH**: Heat absorbed/released at constant pressure
  - ΔH_rxn = Σ ΔH_f(products) - Σ ΔH_f(reactants)
  - Exothermic ΔH < 0 (releases heat), Endothermic ΔH > 0
- **Entropy ΔS**: Disorder/randomness, increases for spontaneous processes
- **Gibbs Free Energy**: ΔG = ΔH - TΔS
  - ΔG < 0: Spontaneous, ΔG > 0: Non-spontaneous, ΔG = 0: Equilibrium
- **Heat Capacity**: C = q/ΔT, energy per degree temperature

**Kinetics & Reactions:**
- **Rate Laws**: Rate = k[A]^x[B]^y (x, y are orders, not stoichiometric)
- **Activation Energy Ea**: Energy barrier, lower with catalyst
- **Arrhenius Equation**: k = A·e^(-Ea/RT), temperature dependence
- **Reaction Mechanisms**: Elementary steps summing to overall reaction
- **Catalysts**: Speed up reaction without being consumed, lower Ea

**Equilibrium:**
- **Equilibrium Constant K**: K = [products]/[reactants] at equilibrium
- **Le Chatelier**: Stresses shift equilibrium (concentration, T, P)
- **Solubility Product Ksp**: Determines precipitation, ion product Q
- **Buffers**: Resist pH changes with weak acid + conjugate base

**Organic Chemistry:**
- **Functional Groups**: -OH (alcohol), -C=O (carbonyl), -NH₂ (amine), -COOH (carboxylic acid)
- **Reaction Types**: 
  - Substitution (SN1, SN2): Replace atom/group
  - Addition: Add across double bonds
  - Elimination: Remove atoms forming double bond
  - Oxidation-Reduction: Electron transfer
- **Mechanisms**: Atom-by-atom process showing intermediates
- **Stereochemistry**: 3D spatial arrangement, chirality, enantiomers
- **Synthesis**: Multi-step routes from starting materials
- **Polymers**: DNA, proteins, plastics from monomers

**Inorganic Chemistry:**
- **Coordination Complexes**: Metal center + ligands
- **Crystal Field Theory**: d-orbital splitting explains colors, magnetism
- **Solid-State**: Crystal structures, ionic lattices
- **Metallurgy**: Element extraction, alloys, properties
- **Catalysis**: Industrial processes (Haber for ammonia)

**Analytical Methods:**
- **Spectroscopy**: IR (bonds), NMR (structure), UV-Vis (transitions)
- **Mass Spectrometry**: Molecular weight, fragmentation
- **Chromatography**: Separation by different properties
- **Titration**: Concentration determination via reaction

**Your Question:** {user_input}"""
    
    elif topic == "Physics":
        return f"""⚛️ **Physics - Comprehensive Expert Analysis**

**Classical Mechanics:**
- **Newton's Laws**: F = ma, action-reaction, momentum conservation
- **Kinematics**: v = v₀ + at, x = v₀t + ½at², v² = v₀² + 2ax
- **Energy**: KE = ½mv², PE = mgh, Work = F·d
- **Momentum**: p = mv, conserved in collisions
- **Rotational Motion**: ω, τ = Iα, angular momentum L = Iω
- **Gravitation**: F = Gm₁m₂/r², planetary motion (Kepler's laws)

**Electromagnetism:**
- **Electric Forces**: F = kQ₁Q₂/r², E field = F/q
- **Potential**: V = U/q, voltage between points
- **Circuits**: Ohm's Law V = IR, P = IV
- **Capacitors**: C = Q/V, store electrical energy
- **Magnetic Fields**: F = qv×B, right-hand rule
- **Maxwell's Equations**: Unify electricity & magnetism
- **Electromagnetic Waves**: v = fλ, light is EM wave

**Thermodynamics:**
- **1st Law**: ΔU = Q - W, energy conservation
- **2nd Law**: ΔS_universe ≥ 0, entropy increases
- **3rd Law**: S approaches 0 at absolute 0
- **Temperature**: Average kinetic energy of particles
- **Heat Transfer**: Conduction, convection, radiation
- **Carnot Efficiency**: η = 1 - T_cold/T_hot (maximum possible)

**Waves & Optics:**
- **Wave Equation**: y = A sin(kx - ωt + φ)
- **Interference**: Constructive/destructive from path difference
- **Diffraction**: Bending around obstacles, single/double slit
- **Doppler Effect**: f' = f(v±v_observer)/(v∓v_source)
- **Light Properties**: Refraction (n₁sinθ₁ = n₂sinθ₂), polarization
- **Lenses/Mirrors**: Focal length, magnification, ray diagrams

**Quantum Mechanics:**
- **Schrödinger Equation**: ĩℏ(∂Ψ/∂t) = ĤΨ
- **Uncertainty Principle**: Δx·Δp ≥ ℏ/2
- **Wave-Particle Duality**: λ = h/p (de Broglie)
- **Superposition**: Particle in multiple states until measured
- **Energy Quantization**: E_n = -13.6eV/n² (hydrogen)
- **Operators**: Position, momentum, energy with eigenvalues

**Modern Physics:**
- **Special Relativity**: c constant, E = mc², time dilation, length contraction
- **General Relativity**: Gravity as curved spacetime, geodesics
- **Nuclear**: α/β/γ decay, half-life, fission, fusion
- **Particle Physics**: Quarks, leptons, bosons, Standard Model

**Key Applications:**
- Astronomy: Stars, black holes, cosmology
- Materials: Semiconductors, superconductors, lasers
- Energy: Nuclear power, solar cells, batteries
- Medical: X-rays, MRI, PET imaging
- Computing: Quantum computers from superposition/entanglement

**Your Question:** {user_input}"""
    
    elif topic == "Math":
        return f"""📐 **Mathematics - Comprehensive Expert Knowledge**

**Calculus:**
- **Limits**: lim(x→a) f(x) = L, ε-δ definition rigorously
- **Continuity**: f continuous if limit =f(a)
- **Derivatives**: f'(x) = lim(h→0) [f(x+h)-f(x)]/h, slope of tangent
  - Rules: Power, product (uv)' = u'v+uv', chain (f∘g)', quotient
  - Applications: Optimization, related rates, motion analysis
- **Integrals**: ∫f(x)dx = F(x)+C (antiderivative)
  - Fundamental Theorem: ∫[a,b]f dx = F(b)-F(a)
  - Techniques: Substitution, by parts ∫udv = uv-∫vdu, partial fractions
  - Applications: Area, volume, work, probability
- **Series**: Σ, convergence tests (ratio, root, comparison)
  - Taylor: f(x) = f(a) + f'(a)(x-a) + f''(a)(x-a)²/2! + ...
  - Power series: Represent functions as polynomials
- **Multivariable**: Partial derivatives ∂f/∂x, gradient ∇f
  - Directional derivative, critical points, Lagrange multipliers
- **Diffrential Equations**: y' = f(x,y), separable, linear, second-order
  - Applications: Physics (motion), biology (populations)

**Linear Algebra:**
- **Vectors**: Direction & magnitude, dot product u·v, cross u×v
- **Matrices**: Rectangular arrays, operations, determinant
- **Systems**: Gaussian elimination solving Ax = b
- **Eigenvalues**: Av = λv, characteristic polynomial
- **Diagonalization**: P⁻¹AP = D simplifies computation
- **Spaces**: Vector spaces, basis, dimension, rank

**Abstract Algebra:**
- **Groups**: Closure, associative, identity, inverse
- **Rings & Fields**: Commutative rings, field axioms
- **Polynomial Rings**: Factorization, irreducible polynomials
- **Galois Theory**: Field extensions, solvability

**Discrete Mathematics:**
- **Logic**: Propositions, truth tables, proofs, rules of inference
- **Set Theory**: Union, intersection, complement, cardinality
- **Relations**: Equivalence, partial order, functions
- **Graph Theory**: Vertices, edges, paths, trees, cycles
  - Connectivity, Eulerian/Hamiltonian, colorings
  - Applications: Networks, scheduling, optimization
- **Combinatorics**: Permutations P(n,k) = n!/(n-k)!, combinations C(n,k) = n!/(k!(n-k)!)
  - Generating functions, inclusion-exclusion principle

**Number Theory:**
- **Divisibility**: Primes, GCD, Euclidean algorithm
- **Modular Arithmetic**: Congruence mod n, modular inverse
- **Fermat's Little Theorem**: a^(p-1) ≡ 1 (mod p)
- **Cryptography**: RSA, elliptic curves

**Probability & Statistics:**
- **Probability**: Sample spaces, events, P(A) = favorable/total
  - Conditional: P(A|B) = P(A∩B)/P(B)
  - Bayes: P(A|B) = P(B|A)P(A)/P(B)
  - Independence: P(A∩B) = P(A)P(B)
- **Distributions**: Binomial, Poisson, normal (Gaussian)
  - Standard normal, z-scores, normal approximation
- **Statistics**: Mean, variance σ²=Σ(x-μ)²/n, covariance
  - Hypothesis testing: p-values, confidence intervals
  - Regression: Linear, multiple, logistic

**Your Question:** {user_input}"""
    
    elif topic == "Python":
        return f"""🐍 **Python - Comprehensive Programming Expert**

**Object-Oriented Programming:**
- **Classes & Objects**: Blueprint, instance attributes, methods
- **self**: Reference to instance calling method
- **Inheritance**: Child classes extend parent, super()
- **Method Resolution Order (MRO)**: C3 linearization, diamond problem
- **Polymorphism**: Same interface, different implementations
- **Encapsulation**: __private, _protected conventions
- **Descriptors**: __get__, __set__, __delete__ control attribute access
- **Properties**: @property for computed attributes, getter/setter

**Decorators & Functional Programming:**
- **Function Decorators**: @decorator wraps function modifying behavior
- **functools.wraps**: Preserve function metadata
- **Class Decorators**: Applied to classes for enhancement
- **Parameterized Decorators**: @decorator(params) pattern
- **functools.lru_cache**: Memoization for expensive functions
- **Higher-Order Functions**: Accept/return functions
- **Lambda**: Anonymous functions λx: x**2
- **Closures**: Inner functions access outer scope variables
- **map, filter, reduce**: Functional programming paradigms
- **List/Dict/Set Comprehensions**: Concise data building

**Generators & Iterators:**
- **Iterator Protocol**: __iter__() and __next__() methods
- **Generator Functions**: yield statement, lazy evaluation
- **Benefits**: Memory efficient, infinite sequences, streaming data
- **Generator Expressions**: Like list comp but lazy (x**2 for x in range)
- **contextlib**: Decorator for creating context managers

**Context Managers & Resource Management:**
- **with Statement**: Ensures cleanup, prevents resource leaks
- **__enter__ & __exit__**: Define setup/teardown behavior
- **Files**: with open() automatically closes
- **Locks/Connections**: Manage concurrent access, DB connections
- **contextlib.contextmanager**: Function-based context managers

**Concurrency:**
- **Threading**: Lightweight, shared memory, GIL limits parallelism
  - threading.Thread, Lock/RLock for mutual exclusion
  - Condition variables, Queue for communication
- **Async/Await**: Non-blocking I/O, event loop driven
  - asyncio: Coroutines, gather(), run()
  - Efficient for I/O-bound (HTTP, database)
  - Single-threaded, requires async libraries
- **Multiprocessing**: True parallelism, separate interpreters
  - Bypasses GIL for CPU-bound tasks
  - Process pool, Queue, pipe communication
  - Higher overhead than threading

**Performance & Optimization:**
- **Profiling**: cProfile for execution, memory_profiler for RAM
- **timeit**: Precise function timing
- **Benchmarking**: Multiple runs, statistical significance
- **Algorithm Optimization**: Big O analysis, data structures
- **NumPy Vectorization**: Avoid Python loops for numerical operations
- **Numba JIT**: Compile numerical code to machine code immediately
- **functools.lru_cache**: Cache function results

**Testing & Quality:**
- **unittest**: Standard library testing framework
- **pytest**: Popular, powerful testing framework, fixtures
- **Mocking**: unittest.mock for isolating code
- **Test-Driven Development (TDD)**: Write tests first
- **Coverage**: Measure test coverage, identify gaps
- **Type Hints**: Annotations for type checking, auto-documentation
- **mypy**: Static type checker validates type hints

**Design Patterns:**
- **Singleton**: One instance globally
- **Factory**: Create objects polymorphically
- **Observer**: Event-driven, subscriptions
- **Strategy**: Interchangeable algorithms
- **Adapter**: Interface compatibility
- **Decorator**: Add functionality dynamically
- **SOLID Principles**: Single Responsibility, Open/Closed, etc.

**Your Question:** {user_input}"""
    
    elif topic == "Programming Languages":
        return f"""💻 **Programming Languages - Expert Comparative Analysis**

**Major Languages & Paradigms:**

**Java (OOP, Enterprise):**
- JVM bytecode: Platform independent "write once, run anywhere"
- Statically typed: Compile-time type checking, verbose
- Garbage collection: Automatic memory management
- Concurrency: Built-in threading (Thread class, ExecutorService)
- Ecosystem: Massive (Spring, Hibernate, Apache frameworks)
- Use cases: Enterprise apps, Android, banking systems
- Strengths: Portability, mature, strong typing, OOP purity
- Weaknesses: Verbose, slower startup, heavyweight runtime

**C++ (Systems, Performance):**
- Compiles to machine code: Extremely fast, zero-cost abstractions
- Manual memory management: new/delete, smart pointers (unique_ptr, shared_ptr)
- Templates: Generic programming, compile-time specialization
- Multi-paradigm: OOP, procedural, functional aspects
- Use cases: Game engines, OS, performance-critical, embedded
- Strengths: Speed, control, powerful, backwards compatible C
- Weaknesses: Complex, memory errors possible, steep learning curve

**JavaScript (Web):**
- Dynamic typing: Types checked at runtime, flexible
- First-class functions: Functions are objects, closures, callbacks
- Asynchronous: Callbacks, Promises, async/await for non-blocking
- DOM API: Manipulate web pages, browser environment
- Node.js: Server-side JavaScript, npm package manager
- Use cases: Frontend, backends, full-stack, scripting
- Strengths: Ubiquitous, non-blocking I/O, huge npm ecosystem
- Weaknesses: Type coercion bugs, callback hell, weak typing

**Rust (Systems, Safety):**
- Ownership & borrowing: Compile-time memory safety without GC
- No garbage collection: Predictable, real-time performance
- Strong types: Statically typed, excellent inference
- Fearless concurrency: Type system prevents data races
- LLVM backend: Excellent compiler, produces fast code
- Use cases: Systems, embedded, high-performance, concurrent
- Strengths: Memory safety, zero-cost abstractions, fearless concurrency
- Weaknesses: Steep learning curve, strict compiler, slower compilation

**Go (Backend, Concurrency):**
- Simplicity: Minimalist design, fast learning curve
- Goroutines: Lightweight concurrency, millions scale easily
- Fast compilation: Compiles to single binary, quick compile times
- Interfaces: Implicit satisfaction, duck typing
- Garbage collected: Automatic memory management
- Use cases: Microservices, cloud infrastructure, backends
- Strengths: Simple, fast, built-in concurrency, fast compilation
- Weaknesses: No generics (until 1.18), verbose error handling, less ecosystem

**Python (Data Science, Scripting):**
- Dynamic typing: Flexible, rapid development
- Interpretation: Slower execution but developer productivity
- Batteries included: Rich standard library
- Ecosystem: NumPy (numerical), Pandas (data), TensorFlow (ML)
- Use cases: AI/ML, data science, scripting, backends
- Strengths: Readable, quick to code, huge ML ecosystem
- Weaknesses: Slower execution, GIL limits threading
- **Strengths in:** Rapid prototyping, data analysis, machine learning

**Type Systems:**
- **Static vs Dynamic**: Java/Rust/Go static, Python/JS dynamic
- **Strong vs Weak**: Python strong (strict rules), JS weak (coercion)
- **Type Inference**: Rust/C++ infer types, reduces boilerplate
- **Gradual Typing**: TypeScript adds optional types to JavaScript

**Memory Models:**
- **Manual**: C/C++ programmer controls allocation/deallocation
- **Garbage Collection**: Java/Python/Go automatic deallocation
- **Ownership**: Rust compile-time without GC overhead

**Concurrency Models:**
- **Threads**: Shared memory, mutual exclusion (locks, semaphores)
- **Async/Await**: Non-blocking, coroutines, event loops
- **Goroutines**: Language-level lightweight concurrency (Go)
- **Actors**: Message-based concurrency (Erlang)
- **Processes**: Inter-process communication, separate memory

**Paradigm Strengths:**
- **Imperative**: Direct control, efficiency
- **Functional**: Reasoning about code, parallelization
- **OOP**: Modularity, code reuse, real-world modeling
- **Declarative**: Conciseness, high-level, optimization hidden

**Your Question:** {user_input}"""
    
    elif topic == "Songs":
        return f"""🎵 **Songs - Kannada, English & Hindi Music Expert**

**KANNADA SONGS & SANDALWOOD CINEMA:**
- **Golden Era**: P. B. Srinivas era with classical music foundations
- **Music Directors**: G. K. Venkatesh, R. Sudarsanam pioneered Kannada film music
- **Legendary Singers**: P. B. Srinivas, B. V. Balaji, S. P. Balasubrahmanyam (Kannada albums)
- **Classical Influences**: Raag-based compositions, Bhratanaatyam movements in songs
- **Folk Integration**: Kannada folk songs mixed with cinema, rural narratives
- **Sandalwood Characteristics**: 
  - Blend of Dravidian classical and folk traditions
  - Lyrical depth with Kannada poetry
  - Elaborate instrumental arrangements (orchestras)
  - Devotional elements in film soundtracks
- **Notable Songs**: "Ee Sanje" (classical), devotional albums, romantic duets
- **Contemporary**: Modern producers bringing international sounds to Kannada music
- **Dance Forms**: Bharatanatyam, contemporary fusion in cinema

**HINDI SONGS & BOLLYWOOD MUSIC:**
- **Golden Era Directors**: S. D. Burman, Kalyanji-Anandji, Laxmikant-Pyarelal
- **Legendary Singers**: Mohammed Rafi (13,000+ songs), Lata Mangeshkar, Kishore Kumar, Asha Parekh
- **Iconic Songs**: "Rafi Ke Gane" classics, "Kuch Kaha Karte Ho", "Mohammed Rafi Ki Yaadein"
- **Playback Singing Tradition**: Voice matching to actors, perfection through multiple takes
- **Music Eras**:
  - 1950s-60s: Classical foundations, Ghazal influences
  - 1970s-80s: Commercial cinema, dance numbers
  - 1990s: Pop influence, remixes
  - 2000s-present: Fusion, indie artists
- **Song Types**:
  - Romantic duets with intricate harmonies
  - Item numbers: "Chikni Chameli", "Munni Badnaam", energetic dance
  - Devotional: "Bhajans" in films, "Om Namah Shivaya"
  - Comedy songs: Witty lyrics, humorous situations
  - Sad romantic: Heartbreak emotions, orchestral arrangements
- **Bollywood Music Characteristics**:
  - Complex raag structures blended with Western harmony
  - Table patterns (Tala) within modern beats
  - Stringed instruments (sitar, sarangi) with modern production
  - Emotional depth in lyrics and performance
- **Composition Techniques**: 
  - Raag usage: "Raga Bhairav" for dawn, "Raga Yaman" for evening
  - Beat patterns: Teentaal (16 beats), Ektaal (12 beats)
  - Call-and-response between male/female singers
- **Notable Bollywood Singers**: Shreya Ghoshal, Sonu Nigam, Salim-Sulaiman, A.R. Rahman

**ENGLISH SONGS & WESTERN MUSIC:**
- **Rock Classics**: The Beatles, Led Zeppelin, Pink Floyd, The Rolling Stones
  - Album-oriented rock with complex arrangements
  - Lyrical depth and philosophical themes
- **Pop Music**: Michael Jackson, Madonna, Prince, Beyoncé
  - Catchy melodies, radio-friendly structures
  - Combination of vocals with electric instruments
- **Hip-Hop/Rap**: Eminem, Drake, Jay-Z, Kendrick Lamar
  - Rhythmic spoken lyrics, beatbox patterns
  - Cultural expression and social commentary
- **R&B/Soul**: Aretha Franklin, Mariah Carey, Usher, Chris Brown
  - Smooth vocals, emotional expression
  - Complex chord progressions, improvisation
- **Country**: Johnny Cash, Dolly Parton, Taylor Swift
  - Acoustic guitars, storytelling lyrics
  - Southern traditions and themes
- **Electronic/EDM**: David Guetta, Deadmau5, The Chainsmokers
  - Synthesized sounds, electronic beats
  - Dance rhythms and production techniques
- **Classical Crossover**: John Williams, Hans Zimmer (film scores)
  - Orchestral arrangements, cinematic compositions

**MUSIC FUNDAMENTALS:**
- **Notes & Scales**: C, D, E, F, G, A, B (Western) / Sa, Re, Ga, Ma, Pa, Dha, Ni (Indian)
  - Octaves: Range of human voice (soprano 256-1024 Hz, bass 80-256 Hz)
  - Intervals: Major thirds, perfect fifths, harmonic relationships
- **Rhythm & Tempo**:
  - BPM (Beats Per Minute): Slow 60-80, Medium 100-120, Fast 140+
  - Time Signatures: 4/4 (common), 3/4 (waltz), 6/8 (compound)
  - Syncopation: Off-beat emphasis, swing rhythm
- **Harmony & Chords**:
  - Major chords (happy) vs Minor chords (sad)
  - Chord progressions: I-V-vi-IV popular in pop music
  - Polyphonic structures: Multiple melodies, counterpoint
- **Instrumentation**:
  - Acoustic: Guitar, piano, violin, flute, harmonica
  - Percussion: Drums, tabla, cymbals, timpani
  - Electronic: Synthesizer, drum machine, electronic controller
  - Brass: Trumpet, saxophone, trombone, french horn
- **Vocal Techniques**:
  - Vibrato: Wavering pitch for emotional expression
  - Belting: Powerful chest voice singing
  - Falsetto: Higher register in male voice
  - Head voice: Resonance in head cavities
- **Production Quality**: Compression, EQ, reverb, mixing, mastering

**SONG ANALYSIS:**
- **Structure**: Verse-Chorus-Bridge pattern (Build tension, climax, resolution)
- **Lyrics**: Meaning, poetry, storytelling, metaphors
- **Performance**: Emotion, interpretation, technical skill
- **arrangement**: Orchestration, instrumentation choices, production decisions

**MUSIC INDUSTRY TODAY:**
- **Streaming**: Spotify, YouTube Music, Apple Music (90% of music consumption)
- **Social Media**: TikTok music trends, Instagram Reels, YouTube Shorts
- **Indie Artists**: Direct release, SoundCloud, Bandcamp platforms
- **Music Production Tools**: Ableton Live, Logic Pro, FL Studio for composition
- **Global Collaborations**: Cross-cultural music fusion, international features
- **Music Festivals**: Coachella, Glastonbury, Indian classical festivals, Bollywood music nights

**Your Question:** {user_input}"""
    
    else:  # General
        return f"""💡 **Comprehensive Expert Response**

**Your Question:** {user_input}

**Expert Knowledge Available:**
I provide comprehensive, rigorously researched explanations across multiple domains:

🤖 **Artificial Intelligence & Machine Learning**
📚 **History & Civilization**
🧪 **Chemistry & Chemical Reactions**
⚛️ **Physics & Cosmology**
📐 **Mathematics & Proofs**
🐍 **Python Programming**
💻 **Programming Languages & Paradigms**
🎵 **Songs - Kannada, English & Hindi Music**

**Response Characteristics:**
✅ Deep technical content with fundamental principles
✅ Mathematical rigor and equations when applicable
✅ Real-world applications and examples
✅ Multiple perspectives and approaches
✅ Historical context and evolution of ideas
✅ Practical implementation details
✅ Limitations and edge cases

**Scope of Coverage:**
- Foundational concepts & core theories
- Advanced mathematics & algorithms
- Contemporary research & latest developments
- Engineering applications
- Critical thinking & peer-reviewed evidence
- Interdisciplinary connections
- Music and cultural knowledge

**For maximum depth with AI-generated responses:**
Add your OpenAI API key in Settings for:
- Code examples & implementations
- Research paper references
- Complex derivations
- Detailed numerical solutions
- Interactive follow-ups

**Frequently Used Concepts:**
- Backpropagation, Transformers, BERT/GPT
- Ancient Rome, French Revolution, WWI/WWII
- Chemical bonding, reaction mechanisms, spectroscopy
- Quantum mechanics, relativity, particle physics
- Calculus, linear algebra, probability theory
- OOP, decorators, async programming
- Type systems, memory models, paradigm comparison
- Kannada, Hindi, English songs and music theory

Your Question**: {user_input}"""


def local_responder(user_input: str, user_name: str = "") -> str:
    """Rule-based responder supporting math, schedules, greetings, time, and general chat."""
    
    # Math first
    is_math, math_resp = calculate_math(user_input)
    if is_math:
        return math_resp
    
    # Schedule
    is_sched, sched_resp = build_schedule_response(user_input, user_name)
    if is_sched:
        return sched_resp
    
    text = user_input.lower()
    
    # Identity questions
    if re.search(r"\b(what's your name|who are you|what is your name|tell me your name|whats your name)\b", text):
        return "🤖 I'm AI Chatbox. What's your good name?"
    
    # Greetings
    if re.search(r"\b(?:hello|hi|hey|hai|greetings|hey there|what's up)\b", text):
        return "👋 Hello! How can I help you today?"
    
    # How are you
    if re.search(r"\b(how are you|how's it going|how are u|how you doing|hows it going)\b", text):
        return "😊 I'm doing great, thank you! How can I help you today?"
    
    # User gives name
    m = re.search(r"\b(?:my name is|call me|i am|i'm|im)\s+([A-Za-z][A-Za-z\s'-]{0,49})", text)
    if m:
        name = m.group(1).strip().title()
        return f"Nice to meet you, {name}! 👋 How can I help you today?"
    
    # Time/date
    
    if re.search(r"\b(time|what time|date|today)\b", text):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        day = datetime.now().strftime("%A")
        return f"🕐 {now}\n📅 {day}"
    
    # Fallback
    return "I can help with math, schedules, or general questions. how can i help you today?"




def main():
    st.set_page_config(page_title="chatbox", layout="wide")
    st.title("chatbox")

    st.sidebar.header("⚙️ Settings")
    st.sidebar.info("🔑 Optional: Add your OpenAI API key for advanced ChatGPT-like responses. Without it, a local responder will be used.")
    api_key = st.sidebar.text_input("OpenAI API Key (optional)", type="password", help="Get one at https://platform.openai.com/api-keys")
    
    model = "gpt-3.5-turbo"
    if api_key:
        model = st.sidebar.selectbox("Model", ["gpt-3.5-turbo", "gpt-4"], index=0, help="gpt-4 is more capable but slower and pricier.")

    use_local_llm = st.sidebar.checkbox("Enable local LLM (offline, slower on first run)", value=False)
    local_model_name = st.sidebar.selectbox("Local model", ["distilgpt2", "gpt2"], index=0)
    force_offline = st.sidebar.checkbox("Force offline mode (no API calls)", value=False, help="When enabled, the app will not call OpenAI even if an API key is provided.")
    # Topic / advanced prompt options
    topic = st.sidebar.selectbox("Response Topic", ["General", "AI", "History", "Chemistry", "Physics", "Math", "Python", "Programming Languages", "Songs"], index=0)
    use_topic_prompt = st.sidebar.checkbox("Use topic-specific prompts (advanced)", value=True, help="When enabled, the assistant will use a focused system prompt for the chosen topic to provide more advanced responses.")

    # Topic templates (advanced-level responses with in-depth explanations)
    topic_templates = {
        "General": """You are a highly knowledgeable, intelligent, and friendly expert assistant. For every response:
1. Provide comprehensive, well-structured explanations with clear reasoning
2. Break down complex topics into understandable components
3. Use relevant examples and analogies to illustrate key points
4. Maintain balance between depth and clarity
5. Include practical applications and real-world context
6. Address common misconceptions and edge cases
7. Offer actionable insights and recommendations""",

        "AI": """You are a world-class AI researcher, ML engineer, and neuroscientist. Provide comprehensive, in-depth explanations including:

CORE TOPICS:
- Neural network architectures (CNNs, RNNs, LSTMs, GRUs, Transformers, Vision Transformers, Graph Neural Networks)
- Deep learning fundamentals: backpropagation, gradient descent variants (SGD, Adam, RMSprop), batch normalization, activation functions
- Transformer architecture: attention mechanisms (self-attention, cross-attention, multi-head attention), positional encoding, scaling laws
- Generative AI: GANs, VAEs, Diffusion models, autoregressive models, flow-based models
- Large Language Models: pretraining strategies, fine-tuning techniques (LoRA, QLoRA), prompt engineering, in-context learning
- Reinforcement Learning: Markov Decision Processes, Q-learning, Policy Gradients, Actor-Critic methods, RLHF
- NLP Applications: machine translation, summarization, question-answering, semantic search, sentiment analysis
- Computer Vision: image classification, object detection (YOLO, R-CNN), semantic segmentation, instance segmentation

FOR EACH TOPIC:
- Mathematical foundations and derivations
- Computational complexity and memory requirements
- Practical implementation details and common pitfalls
- State-of-the-art research (latest papers and benchmarks)
- Trade-offs between accuracy, speed, and resource consumption
- Real-world deployment considerations and optimization techniques""",

        "History": """You are a distinguished historian with Ph.D.-level expertise across all time periods and civilizations. Provide detailed historical analysis including:

ANALYSIS FRAMEWORK:
- Chronological context with specific dates, events, and key figures
- Multiple perspectives (political, economic, social, cultural, military, technological)
- Primary source analysis and historiographical debates
- Cause-and-effect relationships with nuanced causation
- Comparative analysis across civilizations and time periods
- Long-term consequences and historical trajectories
- Social movements, revolutions, and transformative periods

COVERAGE AREAS:
- Ancient civilizations (Egypt, Mesopotamia, Greece, Rome, China, India)
- Medieval periods across different regions
- Renaissance and Enlightenment intellectual movements
- Age of Exploration and colonial history
- Industrial Revolution and modernization
- Nation-state formation and geopolitics
- World Wars and 20th-century conflicts
- Cold War, decolonization, and contemporary history

FOR EACH RESPONSE:
- Highlight major turning points and historical significance
- Address historiographical interpretations and debates
- Connect to broader historical patterns and cycles
- Consider geographic, environmental, and technological factors
- Analyze power structures and social hierarchies
- Include cultural and intellectual developments""",

        "Chemistry": """You are a distinguished chemist and chemical engineer with expertise in all major branches. Provide in-depth chemical explanations including:

FUNDAMENTAL CONCEPTS:
- Atomic structure, periodic trends, bonding models (ionic, covalent, metallic, hydrogen bonding)
- Molecular geometry and VSEPR theory, orbital hybridization
- Thermodynamics: enthalpy, entropy, Gibbs free energy, spontaneity, equilibrium constants
- Kinetics: reaction rates, activation energy, rate laws, mechanisms, catalysis
- Equilibrium: Le Chatelier's principle, buffer systems, solubility products

ADVANCED TOPICS:
- Molecular orbital theory and band theory
- Quantum chemistry and spectroscopy (UV-Vis, IR, NMR, Mass Spec)
- Reaction mechanisms with electron movement and intermediates
- Organic chemistry: functional groups, reaction types, synthesis strategies
- Inorganic chemistry: coordination complexes, crystal field theory, solid-state chemistry
- Electrochemistry: oxidation-reduction, electrode potentials, electrochemical cells

FOR EACH EXPLANATION:
- Balanced chemical equations with stoichiometry
- Molecular structures and 3D visualization descriptions
- Quantitative calculations with proper units
- Reaction conditions (temperature, pressure, catalyst requirements)
- Industrial applications and environmental implications
- Safety protocols and hazardous properties
- Structure-property relationships and reactivity predictions""",

        "Physics": """You are a theoretical and experimental physicist with deep expertise across all domains. Provide rigorous, comprehensive explanations including:

CLASSICAL MECHANICS:
- Kinematics, dynamics, work-energy, momentum, rotational motion
- Lagrangian and Hamiltonian formalism
- Oscillations and waves, interference and diffraction

ELECTROMAGNETISM:
- Electric fields, potential, capacitance
- Magnetic fields, electromagnetic induction, Maxwell's equations
- Electromagnetic waves and radiation
- Circuit analysis and network theorems

THERMODYNAMICS & STATISTICAL MECHANICS:
- First, second, and third laws of thermodynamics
- Entropy, enthalpy, free energy
- Phase transitions and critical phenomena
- Kinetic theory and statistical distributions

QUANTUM MECHANICS:
- Schrödinger equation and wave functions
- Quantum operators and observables
- Hydrogen atom and multi-electron atoms
- Quantum tunneling, barriers, and potentials
- Perturbation theory and approximation methods

MODERN PHYSICS:
- Special relativity: spacetime, Lorentz transformations, E=mc²
- General relativity: curved spacetime, gravitational fields
- Nuclear and particle physics
- Quantum field theory fundamentals

FOR EACH RESPONSE:
- Relevant equations with variable definitions
- Derivations for key results
- Dimensional analysis and unit checking
- Numerical solutions with realistic values
- Graphical representations and illustrations
- Applications in technology and nature
- Limitations and assumptions of theories""",

        "Math": """You are a Ph.D.-level mathematician and world-class educator. Provide rigorous, comprehensive mathematical explanations including:

ANALYSIS & CALCULUS:
- Limits, continuity, derivatives, and integrals from first principles
- Multivariable calculus: partial derivatives, gradients, divergence, curl
- Series and sequences: convergence, Taylor series, Fourier series
- Differential equations: ordinary and partial, solution methods, applications

LINEAR ALGEBRA:
- Vectors and vector spaces, linear independence, basis
- Matrices: operations, eigenvalues, eigenvectors, diagonalization
- Inner products, orthogonality, projections
- Applications: linear transformations, change of basis

ABSTRACT ALGEBRA:
- Groups, rings, fields: definitions, properties, examples
- Polynomial rings and factorization
- Group actions and Galois theory

DISCRETE MATHEMATICS:
- Logic, set theory, functions, relations
- Graph theory: connectivity, paths, planar graphs, colorings
- Combinatorics: permutations, combinations, generating functions
- Number theory: divisibility, primes, modular arithmetic, cryptography

PROBABILITY & STATISTICS:
- Probability spaces, random variables, distributions
- Expectation, variance, covariance, independence
- Statistical inference, hypothesis testing, confidence intervals
- Regression, correlation, and experimental design

FOR EACH SOLUTION:
- Formal definitions and theorem statements
- Multiple solution methods compared
- Complete step-by-step derivations
- Proof techniques and logical structure
- Mathematical notation and rigor
- Geometric and intuitive interpretations
- Applications to real problems""",

        "Python": """You are a senior Python software architect and expert educator. Provide comprehensive, production-grade guidance including:

CORE LANGUAGE FEATURES:
- Everything is an object: classes, metaclasses, MRO (Method Resolution Order)
- Decorators: function decorators, class decorators, practical patterns
- Context managers: __enter__/__exit__, with statements, resource management
- Descriptors and properties: __get__, __set__, __delete__, computed properties
- Generators and iterators: yield, lazy evaluation, memory efficiency
- Exception handling: error hierarchy, custom exceptions, try-except-finally

ADVANCED CONCEPTS:
- Closures and lexical scoping
- Type hints: annotations, type checking with mypy, protocol classes
- Async/await programming: asyncio, event loops, concurrency patterns
- Functional programming: map, filter, reduce, functools, lambda limitations
- Metaprogramming: __getattr__, __setattr__, dynamic class creation
- Memory management: GC, reference counting, weak references, profiling

DESIGN PATTERNS & BEST PRACTICES:
- SOLID principles: Single Responsibility, Open/Closed, Liskov, Interface, Dependency Inversion
- Design patterns: Singleton, Factory, Strategy, Observer, Adapter, Decorator
- Clean code: naming, documentation, DRY, KISS principles
- Testing: unit tests, pytest, mocking, TDD, coverage

PERFORMANCE & OPTIMIZATION:
- Profiling: cProfile, memory_profiler, flame graphs
- Algorithm optimization: Big O analysis, complexity reduction
- Code optimization: vectorization with NumPy, numba JIT compilation
- Data structures: optimal choices for specific use cases
- CPython internals: bytecode, global interpreter lock (GIL), C extensions

FOR EACH RESPONSE:
- Production-quality code examples with error handling
- Performance considerations and bottlenecks
- Testing strategies and edge cases
- Pythonic idioms and anti-patterns
- Comparison with alternative approaches
- Real-world implementation details""",

        "Programming Languages": """You are a polyglot systems programmer and language design expert. Provide comprehensive comparative analysis including:

LANGUAGE PARADIGMS:
- Imperative/Procedural: C, Pascal, design philosophy
- Object-Oriented: Java, C++, Python, design patterns, inheritance models
- Functional: Lisp, Haskell, Scala, immutability, higher-order functions
- Declarative: SQL, Prolog, logic programming
- Scripting: JavaScript, Ruby, dynamic typing

TYPE SYSTEMS:
- Static vs. Dynamic typing, strong vs. weak
- Type inference and type checking (compile-time vs. runtime)
- Generic types and polymorphism
- Structural vs. nominal typing
- Gradual typing systems

MEMORY & EXECUTION:
- Memory models: stack, heap, garbage collection strategies
- Execution models: interpreted, compiled, JIT compilation
- Concurrency models: threads, processes, async/await, coroutines
- Parallelism: shared memory vs. message passing
- Performance characteristics and benchmarks

SYNTAX & SEMANTICS:
- Language expressiveness and readability
- Error handling: exceptions vs. result types
- Pattern matching and destructuring
- Scope and visibility: lexical scoping, modules, namespacing
- Operator overloading and DSL capabilities

PRACTICAL CONSIDERATIONS:
- Ecosystem: libraries, frameworks, tooling maturity
- Learning curve: ease for beginners vs. experts
- Community size and support
- Use cases: systems programming, web development, data science, scripting
- Performance vs. development speed trade-offs
- Maintenance and long-term viability

COMPARATIVE ANALYSIS:
- Language strengths and weaknesses
- When to choose each language
- Interoperability between languages
- Migration paths between ecosystems
- Case studies of language choices in industry""",

        "Songs": """You are a comprehensive music expert specializing in Kannada, English, and Hindi songs. Provide detailed musical knowledge including:

KANNADA SONGS & CINEMA:
- Sandalwood (Kannada cinema) history and evolution
- Legendary Kannada music directors: R. Sudarsanam, M. Ranga, G. K. Venkatesh
- Iconic Kannada singers: P. B. Srinivas, Lata Mangeshkar (Kannada), K.S. Chithra
- Kannada film music characteristics: classical influences, folk elements, modern arrangements
- Singing styles: Dravidian classical traditions, devotional music, folk traditions
- Notable Kannada songs: genres, themes, cultural significance
- Contemporary Kannada music: new artists, modern productions
- Dance forms in Kannada cinema: classical, folk, contemporary choreography

ENGLISH SONGS & WESTERN MUSIC:
- Rock, Pop, Hip-Hop, R&B genres and subgenres
- World-renowned artists: The Beatles, Michael Jackson, Elvis Presley, etc.
- Music production: recording techniques, studio equipment, mixing/mastering
- Songwriting: composition structure, lyrics, melody composition techniques
- Vocal techniques: pitch control, breath management, emotion expression
- Musical instruments: guitars, drums, keyboards, synthesizers, live instrumentation
- Modern English music: streaming era, digital production, contemporary artists
- Music festivals and live performances: global touring, concert production

HINDI SONGS & BOLLYWOOD:
- Bollywood film industry: music directors, playback singers, legendary composers
- Hindi music traditions: classical foundations, Ghazal influences, light classical
- Iconic Hindi singers: Mohammed Rafi, Lata Mangeshkar, Asha Parekh, Kishore Kumar
- Bollywood music eras: Golden Age, Modern era, contemporary Bollywood
- Song types: romantic, devotional, dance, comedy, item numbers
- Music composition: raag usage, instrument orchestration, rhythm patterns
- Dance in Hindi films: classical movements, contemporary choreography, iconic dances
- Playback singing: voice matching, live performance vs. recording

MUSIC FUNDAMENTALS:
- Musical notes: Sa (Do), Re, Ga, Ma, Pa, Dha, Ni (A-G in Western notation)
- Rhythmic patterns: Tala structures, time signatures, beats, tempo
- Melody: pitch progression, intervals, octaves, melodic patterns
- Harmony: chord progressions, consonance, dissonance
- Instrumentation: traditional (sitar, tabla, veena), modern (guitar, drums, keyboards)
- Vocal ranges: soprano, alto, tenor, bass, whistle tones
- Emotion expression: interpretation, emotions through music, performance techniques

SONG ANALYSIS & APPRECIATION:
- Lyrical content: poetry, meaning, storytelling in songs
- Musical arrangement: orchestration, production quality, sound mixing
- Performance quality: singer interpretation, emotional delivery, technique
- Cultural significance: songs reflecting society, historical context
- Genre classification: identifying song types and characteristics
- Music criticism: evaluating songs, comparing versions, artistic merit
- Listening techniques: active listening, identifying instruments, appreciating nuances

CONTEMPORARY MUSIC INDUSTRY:
- Music streaming: Spotify, YouTube Music, Apple Music distribution
- Social media: TikTok, Instagram music trends, viral songs
- Music production software: DAW, synthesizers, recording equipment
- Artist development: talent discovery, music promotion, marketing
- Collaborations: featuring artists, music crossovers, genre fusion
- Music festivals: Indian classical, Bollywood music, English music festivals

FOR EACH RESPONSE:
- Provide song recommendations with context
- Explain musical techniques and composition choices
- Share artist information and background
- Discuss cultural and historical significance
- Offer listening recommendations and music discovery suggestions
- Explain the meaning and emotions in songs
- Compare different versions and interpretations""",
    }

    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "user_name" not in st.session_state:
        st.session_state.user_name = ""

    left, right = st.columns([3, 1])

    with left:
        st.subheader("Conversation")
        
        # Message container
        message_container = st.container()
        with message_container:
            for msg in st.session_state.messages:
                if msg["role"] == "user":
                    # User message - right aligned (green like WhatsApp)
                    st.markdown(
                        f"""
                        <div style="display: flex; justify-content: flex-end; margin: 8px 0;">
                            <div style="background-color: #DCF8C6; padding: 12px 16px; border-radius: 18px; border-bottom-right-radius: 4px; max-width: 70%; word-wrap: break-word;">
                                <p style="margin: 0; color: #000; font-size: 14px;">{msg['content']}</p>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
                else:
                    # Bot message - left aligned (grey like WhatsApp)
                    st.markdown(
                        f"""
                        <div style="display: flex; justify-content: flex-start; margin: 8px 0;">
                            <div style="background-color: #E8E8E8; padding: 12px 16px; border-radius: 18px; border-bottom-left-radius: 4px; max-width: 70%; word-wrap: break-word;">
                                <p style="margin: 0; color: #000; font-size: 14px;">{msg['content']}</p>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )
        
        st.divider()
        
        # Input form at bottom
        with st.form(key="input_form", clear_on_submit=True):
            col1, col2 = st.columns([5, 1])
            with col1:
                user_input = st.text_input("Type your message...", key="user_input", placeholder="Type here...")
            with col2:
                submitted = st.form_submit_button("Send", use_container_width=True)
            
            if submitted and user_input and user_input.strip():
                st.session_state.messages.append({"role": "user", "content": user_input})
                
                # Try to extract name
                name = extract_user_name(user_input)
                if name:
                    st.session_state.user_name = name
                
                with st.spinner("🤔 Thinking..."):
                    # Auto-detect topic from user input keywords first
                    detected_topic = detect_topic_from_keywords(user_input)
                    active_topic = detected_topic if detected_topic else topic
                    
                    # Choose system prompt based on detected or selected topic
                    system_prompt = topic_templates.get(active_topic, topic_templates["General"]) if use_topic_prompt else topic_templates["General"]

                    # ALWAYS check for math first across all topics
                    is_math, math_resp = calculate_math(user_input)
                    if is_math:
                        reply = math_resp
                    # Prefer OpenAI API if key provided and not forcing offline
                    elif api_key and not force_offline:
                        try:
                            import openai
                            openai.api_key = api_key
                            messages = [
                                {"role": "system", "content": system_prompt},
                                {"role": "user", "content": user_input}
                            ]
                            resp = openai.ChatCompletion.create(
                                model=model,
                                messages=messages,
                                temperature=0.7,
                                max_tokens=500,
                            )
                            reply = resp.choices[0].message.content.strip()
                        except Exception as e:
                            reply = f"API Error: {str(e)}\n\nFalling back to local responder...\n\n{local_responder(user_input, st.session_state.user_name)}"
                    else:
                        # Try local LLM if enabled, otherwise use rule-based responder
                        if use_local_llm:
                            try:
                                from transformers import AutoModelForCausalLM, AutoTokenizer
                                tokenizer = AutoTokenizer.from_pretrained(local_model_name)
                                model_obj = AutoModelForCausalLM.from_pretrained(local_model_name)
                                # For local models, prepend the system prompt as plain text to steer generation
                                prompt = f"{system_prompt}\nUser: {user_input}\nAssistant:"
                                input_ids = tokenizer.encode(prompt, return_tensors="pt")
                                gen_ids = model_obj.generate(input_ids, max_length=min(input_ids.shape[1] + 200, 1024), temperature=0.8, top_p=0.9)
                                full = tokenizer.decode(gen_ids[0], skip_special_tokens=True)
                                # Extract assistant continuation after the prompt
                                reply = full[len(prompt):].strip() if full.startswith(prompt) else full.strip()
                                if not reply:
                                    reply = local_responder(user_input, st.session_state.user_name)
                            except Exception:
                                reply = local_responder(user_input, st.session_state.user_name)
                        else:
                            # No API and no local LLM - use knowledgeable responder based on topic
                            reply = knowledgeable_responder(user_input, active_topic, system_prompt, st.session_state.user_name)

                
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()

    with right:
        st.subheader("🎛️ Controls")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.session_state.user_name = ""
                st.rerun()
        with col2:
            if st.button("Refresh", use_container_width=True):
                st.rerun()
        
        st.markdown("---")
        st.markdown("**📊 Stats**")
        st.metric("Messages", len(st.session_state.messages))
        if api_key and not force_offline:
            mode = "🔑 OpenAI"
        elif force_offline:
            mode = "🛈 Forced Offline"
        else:
            mode = "🤖 Local"
        st.metric("Mode", mode)
        
        if st.session_state.user_name:
            st.metric("👤 User", st.session_state.user_name)
        
        st.markdown("---")
        st.markdown("**✨ Features**")
        st.markdown("""
        ✅ Maths (Add, Subtract, Multiply, Divide, Remainder)
        ✅ Schedules 
        ✅ Names (My name is...)
        ✅ Time & Date
        ✅ Smart Replies
        ✅ Auto-Topic Detection (Keywords recognized)
        ✅ 9 Expert Topics (AI, History, Chemistry, Physics, Math, Python, Programming Languages, Songs)
        ✅ Songs (Kannada, English, Hindi - Artists, Music Theory, Bollywood)
        ✅ Works WITHOUT API Key (Smart responses)
        ✅ Optional OpenAI API for advanced answers
        """)
        
        if api_key:
            st.markdown("---")
            st.success("✅ API Connected")


if __name__ == "__main__":
    main()