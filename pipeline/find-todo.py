#!/usr/bin/env python
import glob

'print mc'
allpools = [fn.split('/')[-1] for fn in glob.glob('/gale/netapp/home/wtian/hba/mapping2/hba_pool*_h*_*')]
for pool in allpools:
	#if len( glob.glob(f'/gale/netapp/home/wtian/hba/dataset2/qc/{pool}.QCedCellMeta.pdpkl') ) == 0:
	if len( glob.glob(f'/gale/netapp/home/wtian/hba/dataset2/qc/{pool}.QCedCellMeta.csv') ) == 0:
		print('python preprocess.py', pool)


'print other'
allpools = [fn.split('/')[-1] for fn in glob.glob('/gale/netapp/home/wtian/hba/mapping2/hba_m*_h*_*')]
for pool in allpools:
	#if len( glob.glob(f'/gale/netapp/home/wtian/hba/dataset2/qc/{pool}.QCedCellMeta.pdpkl') ) == 0:
	if len( glob.glob(f'/gale/netapp/home/wtian/hba/dataset2/qc/{pool}.QCedCellMeta.csv') ) == 0:
		print('python preprocess.py', pool)


