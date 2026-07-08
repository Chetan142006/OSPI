from math import acos, atan, ceil, cos, degrees, isfinite, radians, sin, sqrt, tan
import csv
import pandas as pd
import matplotlib.pyplot as plt
#Input Values
# print("Enter all the Input Values ")
# interior_angle_deg=int(input("Enter Interior angle:"))
# fov_x_deg=int(input("Enter Field of View in X:"))
# fov_y_deg=int(input("Enter Field of View in Y:"))
# pixels_x=int(input("Enter Number of Pixels in X:"))
# pixels_y=int(input("Enter Number of Pixels in Y:"))
# overlap_x=float(input("Enter Overlap in X:"))

# overlap_y=float(input("Enter Overlap in Y:"))
# distance_m=float(input("Enter Distance of Object Camera from the corner:"))
# left_len_m=float(input("Enter Length of Left wall from corner:"))
# right_len_m=float(input("Enter Length of Right wall from corner:"))
# n_stereo=int(input("Enter Number of Stereo Images:"))
# n_additional_stereo=input("Do you want to add Additional Stereo Images? (yes/no): ").lower()
# if n_additional_stereo == "yes":
#     n_additional_stereo=int(input("Enter Number of Additional Stereo Images:"))
# else:
#     n_additional_stereo=0
# n_transition=int(input("Enter Number of Transition Images:"))
# n_convergent=int(input("Enter Number of Convergent Images:"))

interior_angle_deg=90
fov_x_deg=64
fov_y_deg=48
pixels_x=5472
pixels_y=3648
overlap_x=0.9
overlap_y=0.9
distance_m=10.0
left_len_m=20.0
right_len_m=20.0
n_stereo=5
n_additional_stereo=0
n_additional_stereo_threshold = 0.5 /(1-overlap_x)
if n_additional_stereo!=0 and n_additional_stereo < n_additional_stereo_threshold:
    n_additional_stereo=n_additional_stereo_threshold
n_transition=3
n_convergent=6

# Calculating Half FOV
theta_x=fov_x_deg/2
theta_y=fov_y_deg/2
#Calculating Exterior angle of building corner
exterior=180-interior_angle_deg

#Calculating delta_theta_x, delta_theta_y
delta_theta_x= 2* theta_x/ pixels_x
delta_theta_y= 2* theta_y/ pixels_y

#Calculate Swath of Stereo Geometry
stereo_swath_x = 2 * distance_m * tan(radians(theta_x))    
# Calculate effective swath of stereo geometry
effective_swath_x = (1.0 - overlap_x) * stereo_swath_x
#Calculate number of images in stereo Zone
num_of_Stereo_images_x = 1.0 / (1.0 - overlap_x) 
num_of_Stereo_images_y = 1.0 / (1.0 - overlap_y)

##Iterative Calculations for each corner type:
if( exterior > 2*theta_x) and (exterior > 0) and (exterior<180):
    psi_lower=theta_x + exterior-90
    psi_higher=90-theta_x
    if(psi_lower < 0 ) or (psi_higher >psi_lower) or (psi_higher>0):
        # If Process A
        #Calculate stereo positions on the wall
        print("Stereo Images")
        print("="*50)
        stereo_positions=[]
        stereo_positions.append(0)
        start_pos = stereo_swath_x / 2.0
        for i in range(1,int(num_of_Stereo_images_x)+1):
            stereo_positions.append(start_pos + float(i-1) * effective_swath_x)
        # print(len(stereo_positions))
        for j in range (1,len(stereo_positions)):
            print(f"Index :{j} and the position of Stereo Image {j} is : {stereo_positions[j]}")

        reduced_theta_stereo=[]
        reduced_theta_stereo.append(0)
        for pos in range(1,len(stereo_positions)):
            reduced_theta_stereo.append(theta_x)
        print(f"Reduced Theta for all Stereo Images is : {reduced_theta_stereo[1:]}")

        #Calculating Additional Stereo Positions on the wall
        if n_additional_stereo >0:
            print("="*50)
            print("additional stereo images")
            print("="*50)
            additional_Stereo_position = []
            additional_Stereo_position.append(0)
            # last_idx_stereo=stereo_positions[-1]
            for i in range(1, int(n_additional_stereo) + 1):
                additional_Stereo_position.append(round((i)* (effective_swath_x),2))
            for j in range (1,len(additional_Stereo_position)):    
                print(f"Index :{j} and the position of Additional Stereo Image {j} is : {additional_Stereo_position[j]}")  

            reduced_theta_additional_stereo=[]
            reduced_theta_additional_stereo.append(0)
            for pos in range(1,len(additional_Stereo_position)):
                reduced_theta_additional_stereo.append(theta_x)
                # print(f"Reduced theta for Additional Stereo Image {pos} is : {reduced_theta_additional_stereo}")
            print(f"Reduced Theta for all Additional Stereo Image is : {reduced_theta_additional_stereo[1:]}")

        #Calculating transition positions

        transition_positions=[]
        if n_transition!=0:
            print("="*50)
            print("Transition Images")
            print("="*50)   
            reduced_theta_transition=[]
            reduced_theta_transition.append(0)
            delta_psi_t=psi_lower/(n_transition+1)
            transition_positions=([delta_psi_t * j for j in range(1,(n_transition+1))])
            print(f"Position of Transition Images is {transition_positions} ")
            print(f"Length of Transition Positions{len(transition_positions)}")
            for k in range(1,len(transition_positions)+1):
                reduced_theta_t= acos(cos(radians(theta_x))*sqrt(cos(radians(transition_positions[k-1]))))-radians(transition_positions[k-1])
                reduced_theta_transition.extend([reduced_theta_t])
                print(f"Reduced theta for Transition Image {k} is : {degrees(reduced_theta_t)}")
            
            
        #Calculating Convergent Zone positions
        czc_positions=[]
        if n_convergent!=0:
            print("="*50)
            print("Convergent Images")
            print("="*50)
            reduced_theta_czc=[]
            reduced_theta_czc.append(0)
            delta_psi_c=(psi_higher-psi_lower)/(n_convergent+1)
            czc_positions=([psi_lower + delta_psi_c * j for j in range(1,(n_convergent+1))])
            print(f"Position of Convergent Images is {czc_positions} ")
            for k in range(1,len(czc_positions)+1):
                reduced_theta_czc_k= acos(cos(radians(theta_x))*sqrt(cos(radians(czc_positions[k-1]))))-radians(czc_positions[k-1])
                reduced_theta_czc.extend([reduced_theta_czc_k])
                print(f"Reduced theta for Convergent Image {k} is : {degrees(reduced_theta_czc_k)}" )
        
        # Calculations of total no.of cameras 
        N=num_of_Stereo_images_x+n_additional_stereo+n_transition+n_convergent
        Rb= delta_theta_x * distance_m
        px_half = pixels_x / 2.0
        res = px_half
        q = 1
        while res >= 10:
            res = res / 10.0
            q = q * 10

        max_pixel = int(ceil(px_half / q) * q)
        # max_pixel=pixels_x//2
        print("Pixel Length:",max_pixel)
        # Sk and Sk_from_wall values
        Sk=[]
        Sk.append(0)
        half_swath=distance_m*tan(radians(theta_x))
        for i in range(1,max_pixel+1):
            Sk.append(half_swath- distance_m*tan(radians(theta_x-i*delta_theta_x)))
            
        # incidence angle for all zones
        pixel_csv_data=[]
        visible_pixels_per_image = {}
        for i in range(1,max_pixel+1):
            incidence_angle_stereo=[]
            incidence_angle_stereo.append(0)
            if n_stereo!=0:
                for j in range(1,len(stereo_positions)):
                    incidence_angle_stereo_deg=degrees(atan((stereo_positions[j]-Sk[i])/distance_m))
                    incidence_angle_stereo.append(incidence_angle_stereo_deg)
            # print()
            # print(f"Incidence Angle Stereo : {incidence_angle_stereo[1:11]}")
            if n_additional_stereo!=0:
                incidence_angle_additional_stereo=[]
                incidence_angle_additional_stereo.append(0)
                for j in range(1,len(additional_Stereo_position)):
                    incidence_angle_additional_stereo_deg=degrees(atan((additional_Stereo_position[j]-Sk[i])/distance_m))
                    incidence_angle_additional_stereo.append(incidence_angle_additional_stereo_deg)
                # print()
                # print(f"Incidence Angle Additional Stereo : {incidence_angle_additional_stereo[1:20]}")
            
            if n_transition!=0:
                incidence_angle_transition=[]
                incidence_angle_transition.append(0)
                for j in range(len(transition_positions)):
                    numerator=Sk[i]*cos(radians(transition_positions[j]))
                    denominator=Sk[i]*sin(radians(transition_positions[j]))+distance_m
                    incidence_angle_transition_deg=degrees(atan(numerator/denominator))
                    incidence_angle_transition.append(incidence_angle_transition_deg)
                    if i==2857:
                        print(f"Index of {i} and Transition position of {transition_positions[j]} and incidence angle is {incidence_angle_transition_deg}")
                # print()
                # print(f"Incidence Angle Transition : {incidence_angle_transition[1:len(transition_positions)+1]}")

            if n_convergent!=0:
                incidence_angle_convergent=[]
                incidence_angle_convergent.append(0)
                # print(f"Sk_from_wall Values:{Sk_from_wall}")
                # print(f"len Czc Positions : {len(czc_positions)}")
                for j in range(len(czc_positions)):
                    numerator=Sk[i]*cos(radians(czc_positions[j]))
                    denominator=Sk[i]*sin(radians(czc_positions[j]))+distance_m
                    incidence_angle_convergent_deg=degrees(atan(numerator/denominator))
                    incidence_angle_convergent.append(incidence_angle_convergent_deg)
                # print()
                # print(f"Incidence Angle Convergent : {incidence_angle_convergent[1:6]}")   

            #convergence angle calculation for ith pixel on wall
            # calculate convergence angle from incidence_angle_stereo[j] to incidence_angle_Stereo[j+1] where j varies from 1 to n_stereo -1 
            # Calculate convergence angle from incidence_angle_stereo[j] to incidence_angle_additional_Stereo[n_Stereo + k] where k varies from   
            
            # Collecting  all incidence angles for the current pixel i into one list
            # Using [1:] to skip the '0' that was appended during initialization
            camera_data = []
            global_id = 1
            if n_stereo != 0:
                for idx, angle in enumerate(incidence_angle_stereo[1:]):
                    camera_data.append(("Stereo", global_id, angle, 0.0, theta_x))
                    global_id += 1
                    
            if n_additional_stereo != 0:
                for idx, angle in enumerate(incidence_angle_additional_stereo[1:]):
                    camera_data.append(("Additional_Stereo", global_id, angle, 0.0, theta_x))
                    global_id += 1
                    
            if n_transition != 0:
                for idx, angle in enumerate(incidence_angle_transition[1:]):
                    psi = transition_positions[idx]
                    fov = degrees(reduced_theta_transition[idx+1]) # Convert back to degrees!
                    camera_data.append(("Transition", global_id, angle, psi, fov))
                    global_id += 1
                    
            if n_convergent != 0:
                for idx, angle in enumerate(incidence_angle_convergent[1:]):
                    psi = czc_positions[idx]
                    fov = degrees(reduced_theta_czc[idx+1]) # Convert back to degrees!
                    camera_data.append(("Convergent", global_id, angle, psi, fov))
                    global_id += 1

            # Count visible pixels for each image
            for zone, cam_id, angle, psi, fov in camera_data:
                if abs(angle) <= fov:
                    visible_pixels_per_image[cam_id] = visible_pixels_per_image.get(cam_id, 0) + 1
                    
            # 2. Right upper pyramid logic to find unique pairs
            valid_pairs = []
            cameras_in_valid_pairs = set() # Uses a Set to automatically get Unique cameras (Union of M and N)
            
            num_cams = len(camera_data)
            for a in range(num_cams):
                for b in range(a + 1, num_cams):
                    zone_a, id_a, angle_a, psi_a, fov_a = camera_data[a]
                    zone_b, id_b, angle_b, psi_b, fov_b = camera_data[b]
                    
                    # 1. VISIBILITY CHECK: Are both cameras capable of seeing this pixel?
                    if abs(angle_a) <= fov_a and abs(angle_b) <= fov_b:
                        
                        conv_angle = 0 # Default to invalid
                        
                        # Helper variables to check if a camera is in the stereo zone
                        is_a_stereo = (zone_a == "Stereo" or zone_a == "Additional_Stereo")
                        is_b_stereo = (zone_b == "Stereo" or zone_b == "Additional_Stereo")

                        # CASE 1: Pair of Stereo Images
                        if is_a_stereo and is_b_stereo:
                            if angle_a != angle_b:
                                if (angle_a >= 0 and angle_b >= 0) or (angle_a <= 0 and angle_b <= 0):
                                    conv_angle = abs(abs(angle_a) - abs(angle_b))
                                elif (angle_a >= 0 and angle_b <= 0) or (angle_a <= 0 and angle_b >= 0):
                                    conv_angle = abs(angle_a) + abs(angle_b)
                        
                        # CASE 2: Pair of Convergent Images (Also applies to Transition Zone images)
                        elif not is_a_stereo and not is_b_stereo:
                            conv_angle = abs((psi_a + angle_a) - (psi_b + angle_b))
                            
                        # CASE 3: Pair of Stereo and Convergent
                        else:
                            # Identify which camera is the Stereo one, and which is Convergent
                            if is_a_stereo:
                                theta_s = angle_a
                                psi_c = psi_b
                                theta_c = angle_b
                            else:
                                theta_s = angle_b
                                psi_c = psi_a
                                theta_c = angle_a
                                
                            # Formula for Stereo-Convergent pair. 
                            # We use absolute difference to protect against sign convention bugs.
                            conv_angle = abs(theta_s + (psi_c + theta_c))
                        
                        # 3. OSPI VALIDITY CHECK: Is convergence angle <= 100 degrees?
                        if 0 < conv_angle <= 100.0:
                            valid_pairs.append(f"({id_a},{id_b})")
                            cameras_in_valid_pairs.add(id_a)
                            cameras_in_valid_pairs.add(id_b)

            # The OSPI Score is the number of unique cameras in the set
            ospi_score = len(cameras_in_valid_pairs)
            
            # Save the row for this pixels
            pixel_csv_data.append({
                "Pixel_Number": i,
                "OSPI_Score": ospi_score,
                "Num_Valid_Pairs": len(valid_pairs),
                "Valid_Pairs": ", ".join(valid_pairs),
                "Unique_Cameras": ", ".join(str(cam) for cam in sorted(cameras_in_valid_pairs))
            })
               
        # Write results to CSV
        csv_columns = ["Pixel_Number", "OSPI_Score", "Num_Valid_Pairs", "Valid_Pairs", "Unique_Cameras"]

        print("="*50)
        print("Visible Pixels Per Image")
        print("="*50)
        visible_pixels_csv_data = []
        for cam_id, count in sorted(visible_pixels_per_image.items()):
            print(f"Image {cam_id}: {count} visible pixels")
            visible_pixels_csv_data.append({"Image_ID": cam_id, "Visible_Pixels": count})
        print("="*50)

        with open('pixel_ospi.csv', 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=csv_columns)
            writer.writeheader()
            for data in pixel_csv_data:
                writer.writerow(data)
        
        print("Successfully saved pixel_ospi.csv")

        df = pd.read_csv('pixel_ospi.csv')
        
        # Plot pixel vs ospi
        plt.figure(figsize=(10, 6))
        plt.plot(df['Pixel_Number'], df['OSPI_Score'], label='OSPI', color='blue')
        plt.xlabel('Pixel Number')
        plt.ylabel('OSPI')
        plt.title('OSPI Curve vs Pixel Number')
        plt.grid(True)
        plt.xlim(0,max_pixel)
        plt.ylim(0,14)
        plt.yticks(range(0,13))
        plt.legend()
        plt.tight_layout()
        plt.savefig('ospi_plot.png')
        print("Plot saved to ospi_plot.png")

           

    if (psi_lower<0) or (psi_higher<=0) or (psi_higher<psi_lower):
        # If Process B
        pass
else:
    print("Convergent Images Geometry cannot form in CZC")

    