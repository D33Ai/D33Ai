# Surf motion from a moving drone

**Roboflow tracking, camera motion and the limits of a single view**

Kellar A. Moore · D33 AI Research · 13 December 2026 · Methods preprint v1.0

[Read the six-page PDF](Surf-Motion-Methods.pdf)

### Abstract

Can a drone replay establish when a surfer gained speed during a cutback? We examined one ride by separating two signals. The hip trace measures movement across the image. The board trace estimates horizontal speed over the ground after accounting for the drone’s rotation, translation and changing distance from the rider.

The central model placed the largest half-second speed gain at 6.10–6.60 s on the ride clock. All 243 model settings gave a positive change over that interval. Only 78 selected those exact endpoints as the largest gain. The direction of change held up better than its timing. No independent instrument established the accuracy of speed, joint angles or deck loading.

All 318 displayed normal-speed board readings matched the model after rounding. However, when the skeleton used a replacement landmark, 50 of 70 comparable knee angles differed from the original calculation by more than 5°.

### Board speed and sensitivity

| Quantity | Central model | 10th–90th percentile |
| --- | --- | --- |
| Cutback at 6.40 s | 18.1 mph | 14.6–22.9 mph |
| Ride peak | 30.8 mph | 27.1–36.1 mph |
| Change over 0.50 s | 6.35 mph | 4.4–8.7 mph |

*Each setting contributes its own peak. The change uses the 6.10–6.60 s interval throughout. These ranges describe sensitivity to assumptions and do not represent statistical confidence.*

### One ride, two clocks

The analysis used a 910 × 512 source at 30 frames per second. The 18 s export contains 330 frames at normal speed and 210 frames replaying part of the same turn at quarter speed. All calculations use the original clock. The enlarged view and slow replay add no independent observations.

Ride time starts at source frame 98, counting from zero. Thus source frame 290 occurs at (290 − 98) / 30 = 6.40 s. The replay starts at 4.85 s of ride time. Each successive replay frame advances the ride clock by 1/120 s.

*Single-case methods preprint. This work has not undergone peer review.*

## What the model tracked

### Image coordinates and model roles

The Roboflow workflow used two pretrained vision models. YOLOv8m-Pose returned up to 17 COCO body landmarks. YOLOv8n-seg identified rider and surfboard regions. The Python workflow ran locally with ONNX Runtime and used Roboflow Supervision for contours [1, 2]. The edited replay reused the saved outputs. The run records support these two models. They do not establish that a language model produced any of the measurements.

The pose pass used a fixed rider crop with a 640-pixel model input. Coordinates were mapped back to the original image before measuring motion, with x increasing rightward and y downward. A second, rider-centered crop supplied candidate replacements. Identity, silhouette agreement, manual exclusions and a minimum joint score of 0.45 governed the displayed landmarks.

### Board association and missing edges

The board search used the rider mask and ankle proximity to choose among candidates. An initial search found boards in 293 frames. Alternate scales and offsets recovered 33 more, and a final pass with additional transformations recovered four. Manual review of 47 reference frames helped constrain the projected board axis. A fitted rail can cross spray where the edge is hidden. Tail positions were estimated throughout.

### Texture tracking and counting rules

Within each mask, the tracker selected high-contrast corners by their minimum eigenvalue. Pyramidal Lucas–Kanade optical flow followed each patch forward and backward. Retention required mask support, similar local appearance, motion consistent with neighboring features and at least four consecutive frames.

| Tracking layer | Distinct IDs | Observations | Frames used |
| --- | --- | --- | --- |
| Body landmarks | 17 sites¹ | 5,151 | 330 / 330 |
| Rider texture | 2,044 | 20,809 | 330 / 330 |
| Board texture | 571 | 3,754 | 302 / 330 |

*Table 1. Tracking counts for one native pass before display filtering. ¹Up to 17 anatomical sites per frame.*

A track ID follows an image patch until tracking ends. Reacquiring the same patch can create a new ID. One observation means one location on one native frame. The pose layer contributed 4,970 fixed-crop and 181 guided-crop observations. Repeated views, interpolated frames, fitted rail points and segment midpoints do not add anatomical sites.

> The export label “380 tracked points” has no verified counting rule in the reviewed records. We therefore report the documented tracking pass separately and make no claim of 380 distinct anatomical landmarks.

## How the speed estimate works

### Camera rotation and perspective

We estimated pan from the apparent motion of distant clouds and a pier. During the turn, the median absolute difference between their angular rates was 0.10°/s. The horizon supplied approximate pitch. Variation in horizontal flow across 79 usable pan windows gave a median effective focal length of 668 pixels. This fit lacks a surveyed camera calibration and an independent check of lens distortion [3].

The fitted nose and tail defined a midpoint. Dividing the projected span by the 1.75 m board length gave a lower bound on local pixels per metre under a weak-perspective approximation. Foreshortening reduced that span when the board pointed toward the camera. We also used the 80th percentile of projected limb and torso lengths relative to their assumed lengths, then smoothed the larger scale cue over time.

### Camera travel and moving water

We projected lower-image water features onto an approximate sea plane, removed rotational flow and combined robust estimates from four image strips. Apparent rider scale near three trough positions anchored camera height. A separate fit used the bearings of three distant surfers. The central model weighted both travel estimates equally over frames 270–330 and tapered the second weight to zero by frames 230 and 370.

Neither water nor drifting surfers provide stationary control. The model estimates ground speed. The current, wave phase velocity and speed of the breaking section along the crest remain unresolved. Adding a wave speed to this estimate could count motion twice. Tracking the breaking section requires its own spatial reference [4].

### Horizontal velocity

Let X point camera-right and Z away from the camera, in metres. Let ω denote apparent background rotation in radians per second, opposite in sign to camera yaw. The camera velocity components Cx and Cz use the same axes.

**Vx = dX/dt − ωZ + Cx    ·    Vz = dZ/dt + ωX + Cz**

The forward component retains approach and retreat. We smoothed the vector magnitude and converted m/s to mph. The half-second change is the current speed minus the speed 15 native frames earlier. It is a change in scalar speed, expressed in mph. A change in heading alone can leave it at zero.

As a check, we held a synthetic target fixed 12 m from a camera rotating at 0.30 radians/s. After correction, the maximum residual speed on interior frames was below 0.0001 m/s. This checks the rotation signs under ideal inputs.

> At 6.40 s, using water alone for camera travel yielded 21.4 mph. Using only the distant surfers gave 15.9 mph. This 5.5 mph spread shows how the choice of reference affects the result.

## What the overlays mean

### Hip motion and torso lean

We fitted a straight line to each coordinate of the hip midpoint over nine consecutive positions centered on the sample. The window spans eight frame intervals, or 0.267 s. Two gaps in the fixed crop used the guided track. The magnitude of the fitted slopes gives pixels per second. The display divides by the largest supported value in the ride and multiplies by 100. A reading of 100% identifies a peak within this clip.

Between 5.20 and 5.70 s, fitted hip speed rose from 33 px/s to its 272 px/s peak. Repeating the fit on fully contained windows of 7, 11 and 13 frames gave peaks of 284, 268 and 264 px/s. The seven-frame peak moved to the closing maneuver. Hip motion still includes the drone’s motion. Torso lean is the angle from screen-up to the hip-to-shoulder midpoint axis, positive toward screen-right.

### Knee flexion and the skeleton

For each side, subtract the included angle between the knee-to-hip and knee-to-ankle vectors from 180°. A straight leg gives 0°. Recomputing all 649 available left or right knee values from the original landmark set reproduced the stored angles within 0.001°. Projection, overlap and spray can still alter the inferred joint position [5].

A second check used the point set selected to draw the skeleton. The angle channel retained the original pose, while the drawing could substitute a guided-crop landmark. Each comparison required a stored angle and three eligible overlay landmarks for the same knee on the same frame.

| Overlay landmark source | Comparable pairs | Difference over 5° |
| --- | --- | --- |
| All three from fixed crop | 459 | 0 |
| At least one guided replacement | 70 | 50 |

*Table 2. Absolute differences in the archive. The 5° cutoff describes discrepancies and carries no clinical meaning.*

These differences measure disagreement between two analysis layers. They do not measure anatomical error. For future scoring, the drawing and readout should use the same accepted points or explicitly flag substitutions.

### Deck load, head direction and illustrative layers

The front/back split came from an earlier pose-based estimate of where the hips fell relative to the feet along the board. The update reused those values. The exact mapping from stance to percentages could not be independently reconstructed. The heat map illustrates a relative shift and supplies no local pressure in pascals, force in newtons or measured center of pressure.

Facial landmarks and reviewed direction cues drive the green line. Eye fixation is unobserved. The skeleton, deck tilt and any rendered water effects illustrate the motion. They supply no measurements of tissue stress, injury risk, fin forces or mechanical power.

## How stable was the result?

### Speed sensitivity

The grid crossed three values for each of five inputs. Effective focal length was 623, 668 or 758 px, body scale was 0.93, 1.00 or 1.07 times baseline, and camera height was 0.86, 1.00 or 1.14 times baseline. Gaussian range smoothing used widths of 9, 12 or 15 frames (standard deviation). Peak weight on the distant surfers was 0.15, 0.50 or 0.85. The middle setting on each axis defined the central model.

We searched 303 overlapping half-second windows among 318 supported board speeds. The largest central gain was 6.35 mph, from 14.43 to 20.78 mph. Its start followed the projected hip-speed peak by 0.40 s. This is a retrospective timing comparison. The data cannot isolate how much speed the rider generated.

| Result | Model settings |
| --- | --- |
| Positive gain in the selected window | 243 / 243 |
| Maximum starts within one frame | 164 / 243 |
| Maximum starts at the exact frame | 78 / 243 |

*The three counts overlap. The middle row allows a shift of one native frame (33 ms) either way. All settings use the same footage and share possible biases.*

### Checks against the 18-second export

We grouped grayscale crops of each readout by visual similarity, read the distinct values and aligned them to the ride clock. We compared rounded displays with the saved analysis. For the slow replay, we interpolated speed at fractional frame times before computing differences and rounding.

| Display field | Matches | Comparison |
| --- | --- | --- |
| Board speed, normal playback | 318 / 318 | Nearest 0.1 mph |
| Board speed, quarter speed | 210 / 210 | Nearest 0.1 mph |
| Half-second change, quarter speed | 210 / 210 | Unrounded speed difference¹ |
| Front and back shares, normal speed | 318 / 318 | Earlier split, including holds |

*Table 3. Display checks use shared inputs. ¹The difference was rounded to 0.1 mph after subtraction.*

The deck record classified 45 estimates as pose-supported, 57 as stance fits and 203 as inferred splits. Another 13 frames repeated a held value and 12 frames were blank. All 305 pairs summed to 100% by construction. Held values represent no new evidence of foot contact.

> For 150 replay frames with both endpoints visible in slow motion, subtracting the two rounded speeds agreed exactly with the displayed change 108 times. The other 42 differed by 0.1 mph, consistent with rounding.

## What would validate the method?

### An independent test on new rides

The present study checks the arithmetic, synchronization and sensitivity of a single ride. It has no synchronized board GPS, drone flight telemetry, instrumented deck or calibrated multiview reference. Independent physical error therefore remains unknown. The following protocol describes future work.

| Quantity | Independent reference and comparison |
| --- | --- |
| Board speed | Synchronize board-mounted high-rate GNSS and inertial data with the drone log. Compare horizontal speed and 0.5 s changes, including turns. |
| Camera and wave | Calibrate the lens and camera pose against surveyed control. Track the breaking crest separately in rectified footage [3, 4]. |
| Joint angles | Use synchronized calibrated cameras and independent landmark review. Compare reprojections in 2D before testing anatomical angles in 3D [5]. |
| Deck loading | Calibrate underfoot force sensors [6]. Compare the front fraction of total normal force in percentage points during confirmed contact. Use a spatial array to test a pressure map. |

Before collecting test rides, define the reference clock, acceptable synchronization error, filtering, exclusion rules and accuracy targets. Align devices with a shared event, measure clock drift and lock the model before evaluating unseen riders and sessions. Report bias, mean absolute error, peak timing error and valid coverage by maneuver and occlusion. Estimate uncertainty across rides, keeping adjacent frames together.

### Contribution and availability

The contribution is the integration of established models with rider and board association, reviewed geometry, camera-motion estimation, sensitivity analysis and synchronized replay. The underlying detectors are third-party models. AI assistance supported analysis checks and manuscript preparation.

The methods and aggregate checks support an independent implementation on new footage. Exact reproduction of this ride requires inputs and review decisions outside this release. The publication contains no source code, model files, video, individual tracks or sensor records.

## References

1. [Roboflow. Workflows. Product documentation.](https://docs.roboflow.com/workflows)
2. [Ultralytics. YOLOv8 models. Pose and instance segmentation.](https://docs.ultralytics.com/models/yolov8)
3. [Lange AMZ et al. (2024). CoastalLens: A MATLAB UAV video stabilization & rectification framework. Journal of Open Source Software 9, 7111.](https://doi.org/10.21105/joss.07111)
4. [Thompson M et al. (2021). Wave peel tracking: A new approach for assessing surf amenity and analysis of breaking waves. Remote Sensing 13, 3372.](https://doi.org/10.3390/rs13173372)
5. [Wade L et al. (2023). Examination of 2D frontal and sagittal markerless motion capture: Implications for markerless applications. PLOS ONE 18, e0293917.](https://doi.org/10.1371/journal.pone.0293917)
6. [de Bona DD, Marques MA, Correia MV (2014). Instrumentation of a surfboard to evaluate surfing performance. IEEE REV, 339–343.](https://doi.org/10.1109/REV.2014.6784184)
