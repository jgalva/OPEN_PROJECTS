import numpy as np
import matplotlib.pyplot as plt

#--------------------------------



# SAFETY FACTORS
K_p = 1
k_m = 1
SF_gapping = 1.4
SF_herz = 1.2

# joint factor
theta = 0.1
embedding = 0.1
scatter = 0.25


# Material cone
E_cone = 1.99E+5
nu_cone =0.27
sigma_y_cone = 1000 

# Material sphere
E_sphere = 1.12E+5
nu_sphere =0.31
sigma_sphere= 813



#External load
F_axial = 6223
F_shear = 9674

# F_axial = 0
#F_shear = 0

#Preload react
F_v_nominal = 35000

F_v_min = F_v_nominal * (1 - scatter) * (1 - embedding)
F_v_max =  F_v_nominal * (1 + scatter) 

# Radius sphere
R_s = 40 # mm


print("Preload, minimum value : " , F_v_min, " N")
print("Preload, maximum value : " , F_v_max, " N")


#--------------------------------------------------------

# PLOTTING



theta_array= [20,25,30]
F_shear_array      = np.arange(0, 50000, 10)

#----------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7,5))
plt.grid(
    visible=True,
    which="major",
    color="#999999",
    linestyle="-",
    linewidth=0.5,
    alpha=0.8,
)

plt.grid(visible=True, which="minor", color="#999999", linestyle="-", alpha=0.8)
plt.minorticks_on()
plt.xlabel("$F_{shear}$ [kN]", fontsize=20)
plt.ylabel("$F_{axial}$. [kN]", fontsize=20)
    
for label in ax.get_xticklabels() + ax.get_yticklabels():
    label.set_fontsize(16)


theta_array= [20,25,30]
F_shear_array      = np.arange(0, 50000, 10)

for theta in theta_array:

    F_axial_gapping = -F_shear_array * 2*np.tan(theta*np.pi/180)  +  F_v_min /SF_herz
    ax.plot(
        F_shear_array /1000,
        F_axial_gapping /1000,
        linestyle="-",
        linewidth=1.5,
        label=r'$\theta=$' + str(theta) + "$^o$",
    )
plt.plot(F_shear/1E3,F_axial/1E3,'bo', label='CAMILA')
plt.plot(SF_gapping*F_shear/1E3,SF_gapping*F_axial/1E3,'ro', label='CAMILA, with $SF_{gapping} $')

ax.set_title("HDRM_GAPPING_LOADS")


#ax.set_xscale("log")
#ax.set_yscale("log")
plt.xlim([0, 30])
plt.ylim([0, 30])
plt.legend()
plt.savefig( 'my_gig.png',  dpi=400) 



print(f"F_axial : {F_axial} N")
print(f"F_shear : {F_shear} N")

print(f"Preload, minimum value : {F_v_min} N")
print(f"Preload, maximum value : {F_v_max} N")


print("Gapping under pure F_axial loading : " ,     F_v_min /SF_herz, " N")

print("Gapping under pure F_shear loading : " ,round( F_v_min /(1.2*2*np.tan(20*np.pi/180)),1)  , " N")
print(2*np.tan(20*np.pi/180))
plt.show()




#-------------------------------------------------------------------------------------------------




E_cone = 1.99E+5
nu_cone =0.27
sigma_y_cone = 1000 

# Material sphere
E_sphere = 1.12E+5

theta = 20
 
E_combined =  (    (1-nu_cone**2)/E_cone  + (1-nu_sphere**2)/E_sphere       ) **(-1)

N_a        =round(       ( F_axial * SF_herz + F_v_max ) / (2*np.pi*R_s*np.sin(theta*np.pi/180) * np.cos(theta*np.pi/180)) , 1)
N_s        =round(        F_shear * SF_herz/ (np.pi * R_s * (np.cos(theta*np.pi/180))**2)    , 1)

sigma_max  = round(      ( E_combined * (N_a + N_s)/(np.pi*R_s))**(0.5)      ,2)

print("F_axial= ",F_axial, " N/" )
print("F_shear= ",F_shear, " N/" )

print("N_a = ",N_a, " N/mm" )
print("N_s = ",N_s, " N/mm" )
print("sigma_max : ", sigma_max, " MPa")


#-------------------------------------------------------------------------------------------------

# Contact case: cylinder against flat surface

E_cone = 1.99E+5
nu_cone =0.27

# Material sphere
E_sphere = 1.12E+5
nu_sphere =0.31

C_e = (1-nu_cone**2)/E_cone + (1-nu_sphere**2)/E_sphere
print("E_asterik :" , 1/C_e )

theta = 20
R_s = 40

K_D = 2 * R_s

print(F_v_max)
b = 1.6 * np.sqrt(N_a*K_D *C_e)
print(b)

#-------------------------------------------------------------------------------------------------
# Contact case: cylinder agains 

E_cone = 1.99E+5
nu_cone =0.27

# Material sphere
E_sphere = 1.12E+5
nu_sphere =0.31

C_e = (1-nu_cone**2)/E_cone + (1-nu_sphere**2)/E_sphere



R_s = 45

K_D = 2 * R_s

print(F_v_max)
b = 1.6 * np.sqrt(N_a*K_D *C_e)
print(b)
#-------------------------------------------------------------------------------------------------

7.77*np.sqrt(F_v_max)

#-------------------------------------------------------------------------------------------------

theta_joint = 0.1

MoS_Gapping = (F_v_min - F_axial*SF_gapping*(1-theta_joint ))/(2*F_shear*SF_gapping*np.tan(20*np.pi/180)) -1
print(MoS_Gapping)

