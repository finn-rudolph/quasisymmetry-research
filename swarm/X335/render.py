"""Orthographic rendering of the actual sampled flux surfaces.

This file handles geometry and hidden-surface removal for the cutaway in
plot.py. Coordinates and colors are interpolated on triangles. No shape
magnification is applied to any surface or field line.
"""
import numpy as np
from matplotlib.colors import to_rgb
from scipy.interpolate import CubicSpline
from scipy.signal import resample


def norm(v):
    return np.sqrt(np.sum(v*v, axis=-1, keepdims=True))


def unit(v):
    return v/np.maximum(1.e-14, norm(v))


def cartesian(rz, phi):
    r, z = np.moveaxis(rz, -1, 0)
    return np.stack((r*np.cos(phi), r*np.sin(phi), z), axis=-1)


class Shell:
    """Periodic cubic sampling at actual (t, physical toroidal angle)."""
    def __init__(self, data, s):
        L = data.leaf(s)
        a = L.alpha
        angle = data.src.a_range
        P = np.asarray(L.X, dtype=float)
        self.X, self.period, self.alpha = P, angle, a
        R = np.hypot(P[...,0], P[...,1])
        z = P[...,2]
        w = P[...,0]+1j*P[...,1]
        phi = a[:,None]+np.angle(w/w[:1])
        phi = phi+np.angle(w[0])[None,:]
        phi = np.concatenate((phi, phi[:1]+angle))
        if np.min(np.diff(phi,axis=0)) < .5*angle/len(a):
            raise ValueError("Nonmonotone toroidal angle at a sampled time")
        x = np.stack((R,z),axis=-1)
        x = np.concatenate((x,x[:1]), axis=0)
        self.sections = [CubicSpline(p,r,bc_type="periodic") for p,r in zip(phi.T,x.swapaxes(0,1))]
        self.s = s

    def section(self, phi):
        """Shape (n_t, n_phi, 2)."""
        return np.stack([cs(phi) for cs in self.sections])

    def midplane(self, phi):
        """Outboard Z=0 crossing at each physical azimuth."""
        nt = self.X.shape[1]
        d = np.arange(-3,4)
        rz = self.section(phi)[d]
        interp = CubicSpline(d, rz, axis=0)
        ids = np.arange(len(phi))
        q = np.zeros(len(phi))
        for _ in range(4):
            q -= interp(q)[ids,ids,1]/interp(q,1)[ids,ids,1]
        val = interp(q)[ids,ids]
        if np.max(np.abs(q)) > 1 or np.max(np.abs(val[:,1])) > 1.e-10:
            raise ValueError("Midplane crossing not found")
        return val[:,0]

    def line(self, k):
        a = self.period*k/len(self.alpha)
        P = resample(self.X[k%len(self.alpha)], 5*self.X.shape[1], axis=0)
        Q = P[:,0]+1j*P[:,1]
        Q *= np.exp(1j*a)
        return np.stack((Q.real,Q.imag,P[:,2]),axis=-1)


def mesh_faces(n,m,wrap=True):
    ids = np.arange(n*m).reshape(n,m)
    if wrap:
        ids = np.concatenate((ids,ids[:1]))
    a,b,c,d = [x.ravel() for x in (ids[:-1,:-1],ids[1:,:-1],ids[:-1,1:],ids[1:,1:])]
    return np.vstack((np.stack((a,b,c),axis=1),np.stack((c,b,d),axis=1)))


class Camera:
    def __init__(self, azimuth=-64, elevation=29):
        self.az = a = np.deg2rad(azimuth)
        e = np.deg2rad(elevation)
        self.eye = np.array([np.cos(e)*np.cos(a), np.cos(e)*np.sin(a), np.sin(e)])
        self.right = np.array([-np.sin(a),np.cos(a),0])
        self.up = np.cross(self.eye,self.right)
        self.light = unit(.6*self.eye+.86*self.up-.38*self.right)
        self.frame = np.stack((self.right,self.up,self.eye),axis=-1)
        self.pts, self.colors, self.faces = [], [], []
        self.N = 0

    def add(self, pts, colors, indices):
        self.pts.append((pts.reshape((-1,3))@self.frame).astype('f'))
        self.colors.append(np.broadcast_to(colors,pts.shape).reshape(-1,3).astype('f'))
        self.faces.append(indices+self.N)
        self.N += pts.size//3

    def band(self, shell, gap, color, lines):
        lo = self.az+np.deg2rad(gap)
        high = self.az+2*np.pi-np.deg2rad(gap)
        phi = np.linspace(lo,high,int(78*(high-lo))+1)
        pts = cartesian(shell.section(phi),phi)
        et = np.roll(pts,-1,axis=0)-np.roll(pts,1,axis=0)
        ep = np.gradient(pts,axis=1)
        n = unit(np.cross(et,ep))
        light = (n @ self.light)[...,None]
        view = (n @ self.eye)[...,None]
        specular = (n @ unit(self.light+self.eye))[...,None]
        lum = .68+.25*np.clip(light,-.48,1.)+.10*view+.07*pts[...,2,None]
        lum = lum*(.78+.22*np.clip(view*6,0,1))
        pigment = np.array(to_rgb(color))
        rgb = pigment*lum+.10*np.maximum(0.,light)
        rgb += .12*np.maximum(0.,specular)**16
        rgb *= 1-.17*np.maximum(0.,1-np.linalg.norm(pts[...,:2],axis=-1))[...,None]
        self.add(pts,np.clip(rgb,0,1),mesh_faces(*pts.shape[:2]))
        for line in lines:
            c = shell.line(line)
            # Clip individual line segments to the visible angular sector.
            angle = np.angle((c[:,0]+1j*c[:,1])*np.exp(-1j*self.az))
            mask = np.abs(angle)>=np.deg2rad(gap)+.003
            self.tube(c, .0026, '#fff8e6', mask=mask)
        return [(lo,pts[:,0]),(high,pts[:,-1])]

    def tube(self, c, radius, color, mask=None):
        d = unit(np.roll(c,-1,axis=0)-np.roll(c,1,axis=0))
        v = unit(np.cross(d,self.eye+.002*self.right))
        w = np.cross(d,v)
        t = np.linspace(0,2*np.pi,8)[None,:,None]
        p = c[:,None]+radius*(v[:,None]*np.cos(t)+w[:,None]*np.sin(t))
        faces = mesh_faces(*p.shape[:2])
        if mask is not None:
            faces = faces[np.all(mask[faces//p.shape[1]],axis=1)]
        self.add(p,np.array(to_rgb(color)),faces)

    def cut(self, cuts, inner, color, edge):
        for phi, outer in cuts:
            if inner is None:
                low = np.broadcast_to(np.array([np.cos(phi),np.sin(phi),0]),outer.shape)
            else:
                low = cartesian(inner.section(np.array([phi]))[:,0], phi)
            t = np.linspace(0,1,5)[None,:,None]
            p = (1-t)*low[:,None,:]+t*outer[:,None,:]
            rgb = np.array(to_rgb(color))*(.86+.13*t)
            self.add(p,rgb,mesh_faces(*p.shape[:2]))
            self.tube(outer,.0033,edge)
            if inner is not None:
                self.tube(low,.0024,edge)

    def render(self, width=2600, margin=.035):
        """Z-buffer with linear interpolation on orthographic scan lines."""
        v = np.concatenate(self.pts)
        span = np.ptp(v[:,:2],axis=0)+2*margin
        scale = width/span[0]
        height = int(np.ceil(span[1]*scale))
        v[:,:2] = (v[:,:2]-v[:,:2].min(axis=0)+margin)*scale
        v[:,1] = height-v[:,1]
        ids = np.concatenate(self.faces)
        y = v[ids,1]
        I = np.take_along_axis(ids, np.argsort(y,axis=1),axis=1)
        ymin, ymax = v[I[:,0],1], v[I[:,2],1]
        attr = np.concatenate((v,np.concatenate(self.colors)),axis=1)
        image = np.full((height,width,3),255,dtype=np.uint8)
        depth = np.full(width,-np.inf)
        for row in range(height):
            active = (ymin<=row)&(ymax>row)
            if not np.any(active):
                continue
            ij = I[active]
            a,b,c = (attr[ij[:,j]] for j in range(3))
            bot = b[:,1]>row
            f = np.where(bot[:,None],a,b)
            g = np.where(bot[:,None],b,c)
            u = a+(c-a)*((row-a[:,1])/(c[:,1]-a[:,1]))[:,None]
            z = f+(g-f)*((row-f[:,1])/(g[:,1]-f[:,1]))[:,None]
            x1 = np.ceil(np.minimum(u[:,0],z[:,0])).astype(int)
            x2 = np.ceil(np.maximum(u[:,0],z[:,0])).astype(int)
            counts = x2-x1
            r = np.repeat(np.arange(len(counts)),counts)
            xx = (x2-np.cumsum(counts))[r]+np.arange(len(r))
            val = u[r]+(z[r]-u[r])*((xx-u[r,0])/(z[r,0]-u[r,0]))[:,None]
            depth.fill(-np.inf)
            np.maximum.at(depth,xx,val[:,2])
            a1 = val[:,2]>=depth[xx]
            image[row,xx[a1]] = np.clip(255*val[a1,3:],0,255).astype('B')
        return image


def cutaway(outer, join, core, width=2600):
    cam = Camera()
    m = len(core.alpha)
    cuts = cam.band(outer, 59, '#e78a46', [0,m,2*m,3*m])
    cam.cut(cuts,join,'#f2ba86','#9e4a22')
    cuts = cam.band(join, 34, '#58718d', [m//3, 10*m//3])
    cam.cut(cuts,core,'#98adc2','#304862')
    cuts = cam.band(core, 12, '#159995', [-5*m//8, -m//3])
    cam.cut(cuts,None,'#73cdc1','#066d6d')
    angle = np.linspace(0,2*np.pi,960,endpoint=False)
    axis = np.stack((np.cos(angle),np.sin(angle),0*angle),axis=-1)
    cam.tube(axis,.006,'#183245')
    return cam.render(width)
