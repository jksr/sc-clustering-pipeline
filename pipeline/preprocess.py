
## ----- config begin -----
template_path = '/gale/netapp/home/wtian/hba/clustering2/pipeline/template/00-library-qc.ipynb'
mapping_dir = '/gale/ddn/human_brain_atlas/mapping2/'
#mcds_dir = '/gale/ddn/human_brain_atlas/dataset2/mcds'
#gene_mcds_dir = '/gale/ddn/human_brain_atlas/dataset2/gene_mcds'
qc_dir = '/gale/ddn/human_brain_atlas/dataset2/qc'
## ----- config end -----


import sys
import os
from pathlib import Path

if len(sys.argv)<2:
	#print(f'Usage {sys.argv[0]} ishalf pool_name, ...')
	print(f'Usage {sys.argv[0]}  pool_name, ...')
	sys.exit(0)

#ishalf = sys.argv[1]
#ishalf = 'True' if ishalf.upper()=='TRUE' else 'False'

mapping_dir = Path(mapping_dir)
#for pool in sys.argv[2:]:
for pool in sys.argv[1:]:
	pool = pool.strip('/').split('/')[-1]
	pool_dir = mapping_dir/pool
	assert pool_dir.exists()

	#os.system( f'papermill {template_path}  {qc_dir}/{pool}.ipynb'
	#			f' -p mapping_path \"{pool_dir}\"'
	#			f' -p half_coverage \"{ishalf}\"'
	#			f' -p output_dir \"{qc_dir}\"'
	#			f' -p lib_name \"{pool}\"' )

	#print( f'papermill {template_path}  {qc_dir}/{pool}.ipynb'
	#			f' -p mapping_path \"{pool_dir}\"'
	#			f' -p half_coverage \"True\"'
	#			f' -p output_dir \"{qc_dir}\"'
	#			f' -p lib_name \"{pool}\"' )
	os.system( f'papermill {template_path}  {qc_dir}/{pool}.ipynb'
				f' -p mapping_path \"{pool_dir}\"'
				f' -p half_coverage \"True\"'
				f' -p output_dir \"{qc_dir}\"'
				f' -p lib_name \"{pool}\"' )

	#summary_path = pool_dir/'MappingSummary.csv.gz'
	#if not summary_path.exists():
	#	df = [ pd.read_csv(x, index_col=0) for x in pool_dir.glob('*/MappingSummary.csv.gz') ]
	#	df = pd.concat(df)
	#	df.to_csv(mapping_path)
	


	





