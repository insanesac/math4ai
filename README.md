# Math4AI: Mathematics Foundations for Artificial Intelligence

A six-phase, notebook-based learning path for the mathematics behind machine learning, computer vision and language models. Start with linear algebra, progress through probability and optimization, then apply the mathematics to vision and Transformers. Each phase includes its own dependencies and notebook material.

## 🎯 Learning Path Overview

This curriculum follows a carefully designed progression where each phase builds upon the previous ones:

```
Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5 → Phase 6
   ↓         ↓         ↓         ↓         ↓         ↓
Linear    Prob &    Calculus  Numerical  Computer   NLP &
Algebra   Stats     & Optim   Methods    Vision     LLMs
```

## 📚 Phase-by-Phase Breakdown

### Phase 1: Core Linear Algebra Mastery
**Directory**: `phase1-linear-algebra-foundations/`
- **Focus**: Vectors, matrices, transformations, decompositions
- **Key Topics**: Dot products, SVD, eigendecomposition, basis changes
- **AI Applications**: Neural networks, computer vision, dimensionality reduction
- **Prerequisites**: Basic high school math
- **Duration**: 2-3 weeks

### Phase 2: Probability & Statistics Foundation  
**Directory**: `phase2-probability-statistics-foundations/`
- **Focus**: Probability theory, distributions, statistical inference
- **Key Topics**: Bayes' theorem, distributions, hypothesis testing, correlation
- **AI Applications**: Bayesian ML, uncertainty quantification, A/B testing
- **Prerequisites**: Phase 1 completed
- **Duration**: 3-4 weeks

### Phase 3: Calculus & Optimization Theory
**Directory**: `phase3-calculus-optimization-theory/`
- **Focus**: Derivatives, gradients, optimization algorithms
- **Key Topics**: Chain rule, gradient descent, convex optimization, Lagrange multipliers
- **AI Applications**: Neural network training, backpropagation, loss minimization
- **Prerequisites**: Phases 1-2 completed
- **Duration**: 3-4 weeks

### Phase 4: Numerical Methods & Advanced Topics
**Directory**: `phase4-numerical-methods-advanced-topics/`
- **Focus**: Computational mathematics, advanced algorithms
- **Key Topics**: Numerical linear algebra, integration, differential equations
- **AI Applications**: Scientific ML, physics-informed networks, computational efficiency
- **Prerequisites**: Phases 1-3 completed
- **Duration**: 2-3 weeks

### Phase 5: Computer Vision Mathematical Foundations
**Directory**: `phase5-computer-vision-mathematics/`
- **Focus**: Geometry, transforms, signal processing for vision
- **Key Topics**: Convolutions, Fourier transforms, geometric transformations
- **AI Applications**: CNNs, image processing, 3D vision, augmentation
- **Prerequisites**: Phases 1-4 completed
- **Duration**: 3-4 weeks

### Phase 6: NLP & Language Model Mathematics
**Directory**: `phase6-nlp-language-model-mathematics/`
- **Focus**: Mathematical foundations of modern NLP and LLMs
- **Key Topics**: Attention mechanisms, transformers, embeddings, information theory
- **AI Applications**: GPT, BERT, attention models, tokenization
- **Prerequisites**: All previous phases completed
- **Duration**: 4-5 weeks

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- Jupyter Notebook/Lab
- Basic programming knowledge

### Installation
```bash
# Clone the repository
git clone https://github.com/insanesac/math4ai.git
cd math4ai

# Set up Python environment
python -m venv math4ai-env
source math4ai-env/bin/activate  # On Windows: math4ai-env\\Scripts\\activate

# Start with Phase 1
cd phase1-linear-algebra-foundations
pip install -r requirements.txt
jupyter notebook
```

### Recommended Study Plan
1. **Complete phases sequentially** - each builds on the previous
2. **Spend 1-2 hours daily** for consistent progress
3. **Work through all exercises** - practice is essential
4. **Take notes** - mathematical concepts need reinforcement
5. **Apply to real problems** - implement concepts in small projects

## 📊 Progress Tracking

Track your progress through the phases:

- [ ] **Phase 1**: Linear Algebra Foundations _(Est. 2-3 weeks)_
- [ ] **Phase 2**: Probability & Statistics _(Est. 3-4 weeks)_  
- [ ] **Phase 3**: Calculus & Optimization _(Est. 3-4 weeks)_
- [ ] **Phase 4**: Numerical Methods _(Est. 2-3 weeks)_
- [ ] **Phase 5**: Computer Vision Math _(Est. 3-4 weeks)_
- [ ] **Phase 6**: NLP & Language Models _(Est. 4-5 weeks)_

**Total estimated time**: 17-23 weeks (4-6 months of consistent study)

## 🎓 Learning Approach

### Interactive Notebooks
Each phase contains:
- **Theory explanations** with visual intuitions
- **Interactive visualizations** to see concepts in action
- **Hands-on exercises** with solutions
- **Real-world AI applications** and examples
- **Practice problems** for self-assessment

### Key Features
- **Progressive difficulty** - concepts build naturally
- **Visual learning** - extensive use of plots and animations
- **Practical focus** - every concept tied to AI applications
- **Self-contained** - each notebook is complete and runnable
- **Modern tools** - uses latest Python libraries and best practices

## 🔧 Technical Requirements

### Software Dependencies
Each phase has its own `requirements.txt`, but common dependencies include:
- NumPy, SciPy, Matplotlib
- Pandas, Seaborn
- Jupyter, IPython
- Scikit-learn
- TensorFlow/PyTorch (advanced phases)

### Hardware Requirements
- **Minimum**: Any modern computer with 4GB+ RAM
- **Recommended**: 8GB+ RAM for smoother experience with visualizations
- **GPU**: Not required but helpful for Phase 5-6 exercises

## 🤝 Contributing

We welcome contributions! Ways to help:
- **Report bugs** or unclear explanations
- **Suggest improvements** to visualizations or exercises  
- **Add new examples** or applications
- **Improve documentation** and explanations
- **Create supplementary materials**

## 📖 Additional Resources

### Recommended Books
- **Linear Algebra**: "Linear Algebra Done Right" by Sheldon Axler
- **Probability**: "A First Course in Probability" by Sheldon Ross
- **Calculus**: "Calculus" by James Stewart
- **ML Math**: "Mathematics for Machine Learning" by Deisenroth, Faisal, Ong

### Online Resources
- Khan Academy (basics review)
- 3Blue1Brown YouTube channel (excellent visualizations)
- MIT OpenCourseWare (advanced topics)
- Coursera/edX mathematics courses

## ⚖️ License

The existing README identifies the educational content as MIT-licensed. A standalone license file was not found in this checkout; no new license is granted by this documentation update.

## 🌟 Acknowledgments

Created for aspiring AI practitioners who want to build solid mathematical foundations. Special thanks to the open-source community for the excellent tools that make this interactive learning experience possible.

---

**Ready to start your mathematical AI journey?** Begin with [Phase 1: Linear Algebra Foundations](phase1-linear-algebra-foundations/) and work your way through each phase systematically. The mathematical foundations you build here will serve you throughout your AI career!

*Happy learning! 🚀*