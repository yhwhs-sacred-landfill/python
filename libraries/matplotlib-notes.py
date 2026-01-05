#!/usr/bin/env python

def example( example_number ):

    import numpy as np
    import matplotlib
    import matplotlib.pyplot as plt

    if example_number == 1:
        fig, ax = plt.subplots()
        ax.plot( np.random.randn(100), np.random.randn(100), 'o')
        plt.show()
                
    elif example_number == 2:
        x = np.arange(0, 10, 0.1);
        y = np.sin(x)
        plt.plot(x, y)
        plt.show()
                
    elif example_number == 3:
        fig, ax = plt.subplots()
        ax.plot( np.random.randn(100), np.random.randn(100), 'o')
        x = np.arange(0, 10, 0.1);
        y = np.sin(x)
        plt.plot(x, y)
        plt.show()
        plt.show()
    
    elif example_number == 4:
        plt.plot([1,3,2,4])
        plt.ylabel('Intensity')
        plt.show()
    
    elif example_number == 5:
        x = [1, 2, 3, 4, 5, 6]
        y = [1, 2, 4, 3, 6, 5]  
        plt.plot( x, y, ':rs' )
        plt.axis( [0, 10, 0, 6])
        plt.xlabel( "X values" )
        plt.ylabel( "Y values" )
        plt.show()

    elif example_number == 6:
        data = [ (1, 0), (2, 0.1 ), (3, 1.1), (4, 1.2), (5, 2.3), (6, 3.5), (7, 5.8) ]
        X = [ x for (x,y) in data ]
        Y = [ y for (x,y) in data ]
        plt.plot( X, Y, ':rs' )
        plt.axis( [0, 8, 0, 6])
        plt.xlabel( "X values" )
        plt.ylabel( "Y values" )
        plt.show()

    elif example_number == 7:
        t = np.arange(1, 10, 0.5)
        plt.plot( t, t**2, 'r^--', t, 3*(t**2)-3, 'bs-' )
        plt.show()

    elif example_number == 8:
        x1 =[ 1, 2, 5, 10, 15, 20]
        y1 =[ 1.5 * x**2 for x in x1 ]
        x2 = range( 5, 30)
        y2 = [ 0.3 * x**2 -5 for x in x2 ]
        plt.plot( x1, y1, "rs--", x2, y2, ":b^")
        plt.show()

    elif example_number == 9:
        t = np.arange( 0, 200, 1)
        N = len( t )
        y = np.random.rand( N )
        x = np.arange( 1, N+1 )
        labels = [ "data"+str(k) for k in range(1, N+1) ]
        samples = [ '' ] * N
        for i in range( 0, N, int(N/5) ):
            samples[i] = labels[i]
        width = 1.0
        plt.plot( x, y )
        plt.ylabel( 'Intensity' )
        plt.xticks(x + width/2.0, samples )
        plt.show()

    elif example_number == 10:
        t = np.arange( 0, 200, 1)
        N = len( t )
        y = np.random.rand( N )
        x = np.arange( 1, N+1 )
        labels = [ "data"+str(k) for k in range(1, N+1) ]
        samples = [ '' ] * N
        for i in range( 0, N, int(N/5) ):
            samples[i] = labels[i]
        width = 1.0
        plt.fill_between( x, 0, y, color='y' )
        plt.ylabel( 'Intensity' )
        plt.xticks(x + width/2.0, samples )
        plt.show()

    elif example_number == 11:
        t = np.arange( 0, 200, 1)
        N = len( t )
        y = np.random.rand( N )
        x = np.arange( 1, N+1 )
        labels = [ "data"+str(k) for k in range(1, N+1) ]
        samples = [ '' ] * N
        for i in range( 0, N, int(N/5) ):
            samples[i] = labels[i]
        width = 1.0
        plt.fill_between( x, y, 1, color='m' )
        plt.ylabel( 'Intensity' )
        plt.xticks(x + width/2.0, samples )
        plt.show()

    elif example_number == 12:
        t = np.arange( 0, 200, 1)
        N = len( t )
        y1 = np.random.rand( N)
        delta = np.random.rand( N )
        y2 = y1 + delta/2
        x = np.arange( 1, N+1 )
        labels = [ "data"+str(k) for k in range(1, N+1) ]
        samples = [ '' ] * N
        for i in range( 0, N, int(N/5) ):
            samples[i] = labels[i]
        width = 1.0
        plt.fill_between( x, 0, y1, color='m' )
        plt.fill_between( x, y1, y2, color='y' )
        plt.axis( [0, N, 0, max(y2)] )
        plt.ylabel( 'Intensity' )
        #plt.xticks(x + width/2.0, samples )
        plt.show()

    elif example_number == 13:
        y = [ 3, 10, 7, 5, -3, 4.5, 6, 8.1]
        N = len( y )
        x = range( N )
        width = 1/1.5
        plt.bar( x, y, width, color="magenta" )
        plt.show()

        data = [ ("data1", 34), ("data2", 22),
                ("data3", 11), ( "data4", 28),
                ("data5", 57), ( "data6", 39),
                ("data7", 23), ( "data8", 98)]
        N = len( data )
        x = np.arange(1, N+1)
        y = [ num for (s, num) in data ]
        labels = [ s for (s, num) in data ]
        width = 1
        bar1 = plt.bar( x, y, width, color="y" )
        plt.ylabel( 'Intensity' )
        plt.xticks(x + width/2.0, labels )
        plt.show()

    elif example_number == 14:
        t = np.arange( 0, 200, 1)
        N = len( t )
        y = np.random.rand( N )
        x = np.arange( 1, N+1 )
        labels = [ "data"+str(k) for k in range(1, N+1) ]
        samples = [ '' ] * N
        for i in range( 0, N, int(N/5) ):
            samples[i] = labels[i]
        width = 1.0
        bar1 = plt.bar( x, y, width, color="y" )
        plt.ylabel( 'Intensity' )
        plt.xticks(x + width/2.0, samples )
        plt.show()

    elif example_number == 15:
        # the number of bins
        N = 12  

        # the samples
        samples = np.array([1, 1, 1, 3, 2, 5, 1, 10, 10, 8])

        n, bins, patches = plt.hist( samples, N, facecolor="magenta", 
                                      range=[1,N], normed=True )
        plt.xlabel( 'bins' )
        plt.ylabel( 'Probability' )
        plt.show()

    elif example_number == 16:
        #--- the two samples ---
        samples1 = np.array([1, 1, 1, 3, 2, 5, 1, 10, 10, 8])
        samples2 = np.array([6, 6, 6, 1, 2, 3, 9, 12 ] )
        N = 12 # number of bins
        hist1 = [0] * (N)
        hist2 = [0] * (N)
        #--- create two histograms. Values of 1 go in Bin 0 ---
        for x in samples1:
            hist1[x-1] += 1
        for x in samples2:
            hist2[x-1] += 1
        #--- display the bar-graph ---        
        width = 1
        p1 = plt.bar( np.arange(0,N)+0.5, hist1, width, color='y' )
        p2 = plt.bar( np.arange(0,N)+0.5, hist2, width, color='m', bottom=hist1 )
        plt.legend( (p1[0], p2[0]), ( 'hist1', 'hist2' ) )
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Count' )
        plt.xticks( np.arange( 1,N+1 ) )
        plt.show()

    elif example_number == 17:
        #--- the two samples ---
        samples1 = [1, 1, 1, 3, 2, 5, 1, 10, 10, 8]
        samples2 = [6, 6, 6, 1, 2, 3, 9, 12 ] 
        samples3 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 11, 12]
        
        N = 12 # number of bins
        hist1 = np.array([0] * N )
        hist2 = np.array([0] * N )
        hist3 = np.array([0] * N )
        
        #--- create two histogram. Values of 1 go in Bin 0 ---
        for x in samples1:
            hist1[x-1] += 1
        for x in samples2:
            hist2[x-1] += 1
        for x in samples3:
            hist3[x-1] += 1

        #--- display the bar-graph ---        
        width = 1
        p1 = plt.bar( np.arange(0,N)+0.5, hist1, width, 
                color='#9932cc' )
        p2 = plt.bar( np.arange(0,N)+0.5, hist2, width, 
                color='#ffa500', bottom=hist1 )
        p3 = plt.bar( np.arange(0,N)+0.5, hist3, width, 
                color='#d2691e', bottom=hist1+hist2 )
        plt.legend( (p1[0], p2[0], p3[0]), ( 'hist1', 'hist2', 'hist3' ) )
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Count' )
        #plt.axis([1, 46, 0, 6])
        plt.xticks( np.arange( 1,N+1 ) )
        plt.axis( [width/2.0, N+width/2.0, 0, max( hist1+hist2+hist3)] )
        plt.show()

    elif example_number == 18:
        N = 12
        samples1 = np.array([1, 1, 1, 3, 2, 5, 1, 10, 10, 8])
        samples2 = np.array([5,5,5,5,6,7,1,1,2,12,12,12,9,3,4])
        
        plt.figure( 1 )
        plt.subplot( 2, 1, 1 ) # 2 rows, 1 column, figure 1
        n1, bins1, patches1  = plt.hist( samples1, N, facecolor="m", 
                                      range=[1,N], normed=True )
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Probability (magenta)' )
        
        plt.subplot( 2, 1, 2 )
        n2, bins2, patches2  = plt.hist( samples2, N, facecolor="y", 
                                      range=[1,N], normed=True )
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Probability (yellow)' )
        plt.show()

    elif example_number == 19:
        N = 12 # the number of bins
        samples1 = np.array([1, 1, 1, 3, 2, 5, 1, 10, 10, 8])
        samples2 = np.array([5,5,5,5,6,7,1,1,2,12,12,12,9,3,4])
        samples3 = np.array([1,2,3,4,5,6,6,7,8,9,10,10,11,12])
        samples4 = np.array([1,2,2,2,2,2,2,2,2,10,11,12])
        plt.figure( 1 )
        #--- top left ---
        plt.subplot( 2, 2, 1 ) 
        n1, bins1, patches1  = plt.hist( samples1, N, facecolor="m", 
                                      range=[1,N], normed=True )
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Probability (magenta)' )
        plt.title( "Sample 1 Frequencies")
        
        #--- top right ---
        plt.subplot( 2, 2, 2 )
        n2, bins2, patches2  = plt.hist( samples2, N, facecolor="y", 
                                      range=[1,N], normed=True )
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Probability (yellow)' )
        plt.title( "Sample 2 Frequencies")

        #--- bottom left ---
        plt.subplot( 2, 2, 3 )
        n3, bins3, patches3  = plt.hist( samples3, N, facecolor="grey", 
                                      range=[1,N], normed=False )
        plt.title( "Sample 3 Counts")
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Count (grey)' )
        
        #--- bottom right ---
        plt.subplot( 2, 2, 4 )
        n4, bins4, patches4  = plt.hist( samples4, N, facecolor="r", 
                                      range=[1,N], normed=False )
        plt.title( "Sample 4 Counts")
        plt.xlabel( 'Bins' )
        plt.ylabel( 'Count (red)' )

        plt.show()

    else:
        print("Nigga please... Ain't no example number " + example_number)
