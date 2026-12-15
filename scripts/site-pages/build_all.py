"""Rebuild the three index pages of the site: claims, research needs and model parameters.

usage: python scripts/site-pages/build_all.py
"""
import os, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
for name in ('build_claims.py', 'build_research_needs.py', 'build_model_parameters.py'):
    print('==', name)
    runpy.run_path(os.path.join(HERE, name), run_name='__main__')
