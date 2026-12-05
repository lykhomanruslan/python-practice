# Python Practice

**A self-practice collection by Ruslan Lykhoman**

I use these scripts to practice Python, work through algorithm problems, and experiment with numerical computing and machine learning. Each file captures a small exercise or experiment I can revisit on its own.

| Topic | Examples |
| --- | --- |
| Python fundamentals | [Prime numbers](primes.py), [palindromes](palindrome.py), and [digit sums](sumdigits.py) |
| Algorithms | [Memoized Fibonacci](fibonacci_memo.py), [insertion sort](isort.py), [subsets](subsets.py), and [maze runner](maze_runner.py) |
| Data structures | [AVL tree](avl.py), [linked list](linked.py), [min-heap](minheap.py), and [hash buckets](hashbucket.py) |
| Math and numerical computing | [Newton's method](Newton%27s%20method.py) and [matrix calculations](calculateMatrix.py) |
| Machine learning experiments | [GAN interpolation](gan_interpolation_pretrained.py) and [Grad-CAM](gradcam_poster.py) |

Many exercises use the standard library. The numerical and machine learning scripts may need NumPy, SciPy, Matplotlib, PyTorch, torchvision, or Pillow. Some scripts also expect console input, local data files, or model weights. Check the individual script for its inputs before running it.

## Grad-CAM example

The [Grad-CAM experiment](gradcam_poster.py) shows the original input, a heatmap of the regions that influenced the model's prediction, and the heatmap overlaid on the photo.

![Grad-CAM result showing the original photo, heatmap, and overlay](docs/gradcam_result.png)
