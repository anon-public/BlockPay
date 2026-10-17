class Block:
    
    '''
    Block storage container for stroing transactions
    '''

    def __init__(self,hg,Blksize,Blkhead,TxCount,Txs):
        self.hg = hg
        self.Blksize = Blksize
        self.Blkhead = Blkhead
        self.TxCount = TxCount
        self.Txs = Txs
    



