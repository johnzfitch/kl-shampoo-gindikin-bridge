# vendor/

Third-party code, kept in-tree so the experiments and figures in this repository
run against the exact source they were measured on.

## online-kl-shampoo-release

Online KL Shampoo (OKLS), by Tilde Research.

- Upstream: <https://github.com/tilde-research/online-kl-shampoo-release>
- Vendored at commit `bf6fc6b117ce1d9a3d3250f6374d295515057170` ("complete HPs",
  2026-07-28).
- The clone's `.git` directory was removed so the tree lives as ordinary files
  here. Nothing was modified: the working tree matches that commit exactly, with
  one addition, `blog-post.html`, which was saved alongside it and is not
  upstream content.

All copyright in this directory belongs to its original authors. It is included
under whatever terms the upstream repository grants; upstream shipped no LICENSE
file at the commit above. If you want to use OKLS itself, take it from upstream
rather than from here — this copy is frozen for reproducibility, not maintained.

`experiments/r1_thompson_certificate.py`, `experiments/r1b_fp16_decomposition.py`
and `paper/paper_figures.py` import `okls.scaled_cans_coupled_ns` from this
directory.
