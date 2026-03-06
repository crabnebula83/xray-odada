import numpy as np
import matplotlib.pyplot as plt

plt.style.use('MyStyle.mplstyle')


def PlotSpectrum(spectrum, model=None, **kwargs):
    
    ene_np = np.asarray(spectrum.energies)
    ene = (ene_np[:,0] + ene_np[:,1])/2.
    bin_width = (ene_np[:,1] - ene_np[:,0])/2.

    spec = np.asarray(spectrum.values)

    var_sp = np.asarray(spectrum.variance)
    
    bgd = np.asarray(spectrum.background.values)
    
    var_bgd = np.asarray(spectrum.background.variance)
    
    err = np.sqrt(var_sp + var_bgd)
    
    sp_c = (spec-bgd)/bin_width/2.
    err_c = err/bin_width/2.
    
    plt.clf()

    fig = plt.figure(figsize=(13,10))
    
    if model is None:
        
        ax=fig.add_axes([0.12,0.1,0.8,0.7])

        ax.errorbar(ene, sp_c, xerr=bin_width, yerr=err_c, fmt='o', **kwargs)
        
        ax.set_xlabel('Energy [keV]')
        ax.set_xscale('log')
        ax.set_yscale('log')
    
    
    else:
        
        ax=fig.add_axes([0.12,0.3,0.8,0.7])
        ax_res=fig.add_axes([0.12,0.1,0.8,0.2])
        
        if len(model.folded(1)) != len(bin_width):
            noti = np.asarray(spectrum.noticed)-1

            mod = model.folded(1)[noti]/bin_width/2.
            
        else:
            mod = model.folded(1)/bin_width/2.

        resid = (sp_c - mod) / err_c
        
        ax.errorbar(ene, sp_c, xerr=bin_width, yerr=err_c, fmt='o', **kwargs) 
        
        ax.plot(ene, mod)   
        
        ax.set_xscale('log')
        ax.set_yscale('log')
        
        xlim = ax.get_xlim()
        
        ax_res.errorbar(ene, resid, xerr=bin_width, yerr=1.0, fmt='o', **kwargs)
        
        ax_res.plot(ene, np.zeros(len(ene)), '--', color='black')
        ax_res.set_xlim(xlim)
        
        ax_res.set_xlabel('Energy [keV]')
        ax_res.set_ylabel('$\chi$')
        
        ax_res.set_xscale('log')

        
    ax.set_ylabel('Spectrum [cts/s/keV]')

    
    return fig


