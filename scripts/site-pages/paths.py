"""Shared paths. Override with environment variables if the folders move."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
CONTENT = os.environ.get('SITE_CONTENT', os.path.join(REPO, 'content')).replace('\\', '/').rstrip('/') + '/'
DATA = os.path.join(HERE, 'data')
DESKTOP = os.path.join(os.path.expanduser('~'), 'OneDrive', 'Área de Trabalho')
ZOTERO_NOTES = os.environ.get('ZOTERO_NOTES', os.path.join(DESKTOP, 'Zotero Notes')).replace('\\', '/').rstrip('/') + '/'
S1_XLSX = os.environ.get('S1_XLSX', os.path.join(DESKTOP, 'Papers_model', 'Submission_BSE', 'S1_Aquaponics_NPV_Model.xlsx'))
