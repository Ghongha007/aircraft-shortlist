# aircraft-shortlist

<p align="center"><a href="https://huggingface.co/spaces/Ghongha007/aircraft-shortlist"><img src="assets/banner.svg" width="100%" alt="Animation: a photo of an aircraft is scanned, cropped and turned into numbers, and a shortlist of five candidate types fills in. Three real test results: F-22 first, An-12 first, and Mi-24 second behind the Mi-28, flagged as a close call."></a></p>

Upload a photo of a military aircraft and get a **shortlist of candidate types to compare**, each with an openly
licensed reference photo and the recognition features to check: wings, engines, fuselage and tail.

**Try it in your browser:** [huggingface.co/spaces/Ghongha007/aircraft-shortlist](https://huggingface.co/spaces/Ghongha007/aircraft-shortlist).
The model runs in your browser tab. Your photo is not uploaded anywhere. The page downloads the model from Hugging
Face and its runtime from jsDelivr, which see your IP address as with any web page; the photo itself never leaves
the browser.

> **This is not an identification.** It is an AI model's guess at which of 59 types a photo looks most like. It
> is often wrong, especially between look-alikes and on small, distant or blurry aircraft. It always lists its nearest
> matches, even when the aircraft is a type it doesn't know. Confirm a type yourself from the features, and ideally
> from more than one photo and source.

## What you get

- The five closest types, each with a reference photo from Wikimedia Commons (credited), its role and country of
  origin, its look-alikes, and its wings, engines, fuselage and tail as described in the US Army's recognition manual.
- A **close-call** note when the first two candidates scored almost the same.
- Drag a box around the aircraft to compare just that part of the photo. A tight crop helps a lot with small aircraft.

## The 59 types

Every type the tool knows, with the reference photo it shows. Behind each one are 9 to 30 reference photos of that type (most have 25 or more).

<p align="center"><img src="assets/types.jpg" width="100%" alt="A grid of 59 photos, one for each aircraft type the tool knows: fighters, bombers, transport and surveillance aircraft, drones and helicopters."></p>

<details><summary>Photo credits for the grid</summary>

Numbers match the grid. Photos resized and cropped; each keeps its own licence.

1. **F-16**: [180th FW flies training sortie 150625-F-FY748-287](https://commons.wikimedia.org/wiki/File%3A180th_FW_flies_training_sortie_150625-F-FY748-287.jpg) by Tech. Sgt. Amber Williams, Public domain
2. **F-15**: [UK Low Flying Area Action 2024 6WAL8234 (53763861026)](https://commons.wikimedia.org/wiki/File%3AUK_Low_Flying_Area_Action_2024_6WAL8234_%2853763861026%29.jpg) by wallycacsabre, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
3. **F-22**: [130301-F-MQ656-759 (8523298576)](https://commons.wikimedia.org/wiki/File%3A130301-F-MQ656-759_%288523298576%29.jpg) by U.S. Pacific Air Forces, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
4. **F-35**: [F-35 Integrated Test Force (11594679385)](https://commons.wikimedia.org/wiki/File%3AF-35_Integrated_Test_Force_%2811594679385%29.jpg) by US Air Force from USA, Public domain
5. **F/A-18**: [Sion 1986 Display Canadian CF-18](https://commons.wikimedia.org/wiki/File%3ASion_1986_Display_Canadian_CF-18.jpg) by Anidaat, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
6. **A-10**: [A-10s provide CAS for OIR 150130-F-MG591-256](https://commons.wikimedia.org/wiki/File%3AA-10s_provide_CAS_for_OIR_150130-F-MG591-256.jpg) by Staff Sgt. Perry Aston, Public domain
7. **F-14**: [US Navy 021015-N-1810F-005 An F-14A Tomcat from the Black Knights of Fighter Squadron One Five Four (VF-154)](https://commons.wikimedia.org/wiki/File%3AUS_Navy_021015-N-1810F-005_An_F-14A_Tomcat_from_the_Black_Knights_of_Fighter_Squadron_One_Five_Four_%28VF-154%29.jpg) by U.S. Navy photo by Photographer’s Mate 3rd Class Calvert T. Frantom., Public domain
8. **Typhoon**: [30+20 aircraft at Trollenhagen](https://commons.wikimedia.org/wiki/File%3A30%2B20_aircraft_at_Trollenhagen.jpg) by bomberpilot, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
9. **Rafale**: [French Air Force Dassault Rafale at Dubai Airshow 2021](https://commons.wikimedia.org/wiki/File%3AFrench_Air_Force_Dassault_Rafale_at_Dubai_Airshow_2021.jpg) by Mztourist, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
10. **Gripen**: [Gripen at Eielson Air Base July 2006](https://commons.wikimedia.org/wiki/File%3AGripen_at_Eielson_Air_Base_July_2006.jpg) by Staff Sgt. Joshua Strang, Public domain
11. **Mirage 2000**: [Dassault Mirage 2000-5 participating in Odyssey Dawn (cropped)](https://commons.wikimedia.org/wiki/File%3ADassault_Mirage_2000-5_participating_in_Odyssey_Dawn_%28cropped%29.jpg) by U.S. Navy Photo by Paul Farley, Public domain
12. **Tornado**: [Panavia Tornado of the German Air Force over Nordhorn Range Germany016](https://commons.wikimedia.org/wiki/File%3APanavia_Tornado_of_the_German_Air_Force_over_Nordhorn_Range_Germany016.jpg) by Photo-Concepte.de, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
13. **Hawk**: [Omani BAe Hawk Ullswater (52087311238)](https://commons.wikimedia.org/wiki/File%3AOmani_BAe_Hawk_Ullswater_%2852087311238%29.jpg) by wallycacsabre, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
14. **Harrier II**: [AFSOC joint air refueling during Emerald Warrior 25.1 (8870142)](https://commons.wikimedia.org/wiki/File%3AAFSOC_joint_air_refueling_during_Emerald_Warrior_25.1_%288870142%29.jpg) by U.S. Air Force photo by Staff Sergeant Tyler McQuiston, Public domain
15. **Super Tucano**: [EMB-314 Super Tucano TNI-AU](https://commons.wikimedia.org/wiki/File%3AEMB-314_Super_Tucano_TNI-AU.jpg) by TNI Angkatan Udara, Public domain
16. **MiG-21**: [MiG-21MF (12866082514)](https://commons.wikimedia.org/wiki/File%3AMiG-21MF_%2812866082514%29.jpg) by Rob Schleiffert, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
17. **MiG-29**: [НУОУ 3](https://commons.wikimedia.org/wiki/File%3A%D0%9D%D0%A3%D0%9E%D0%A3_3.jpg) by Марина Дубовчук, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
18. **MiG-31**: [NavalAviationTraining2020-12](https://commons.wikimedia.org/wiki/File%3ANavalAviationTraining2020-12.jpg) by Ministry of Defence of the Russian Federation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
19. **Su-24**: [Су-24 Черняховск. Учения 2025](https://commons.wikimedia.org/wiki/File%3A%D0%A1%D1%83-24_%D0%A7%D0%B5%D1%80%D0%BD%D1%8F%D1%85%D0%BE%D0%B2%D1%81%D0%BA._%D0%A3%D1%87%D0%B5%D0%BD%D0%B8%D1%8F_2025.jpg) by Followgura, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
20. **Su-25**: [SU-25 UTG RF-33729 03 yellow (15017651967)](https://commons.wikimedia.org/wiki/File%3ASU-25_UTG_RF-33729_03_yellow_%2815017651967%29.jpg) by Aleksander Markin, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
21. **Su-27**: [Su-27SM3 in flight, Celebration of the 100th anniversary of Russian Air Force](https://commons.wikimedia.org/wiki/File%3ASu-27SM3_in_flight%2C_Celebration_of_the_100th_anniversary_of_Russian_Air_Force.jpg) by Vitaly V. Kuzmin, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
22. **J-10**: [Chengdu J-10 - 殲-10](https://commons.wikimedia.org/wiki/File%3AChengdu_J-10_-_%E6%AE%B2-10.jpg) by Russian Ministry of Defence, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
23. **JF-17**: [JF-17 Thunder 3](https://commons.wikimedia.org/wiki/File%3AJF-17_Thunder_3.jpg) by New York-air, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
24. **B-1B**: [B-1B Lancer in April 2010](https://commons.wikimedia.org/wiki/File%3AB-1B_Lancer_in_April_2010.jpg) by Desiree N. Palacios, Public domain
25. **B-2**: [B-2 Spirt takes off and lands at RAAF Amberley, Australia during BTF mission (8631704)](https://commons.wikimedia.org/wiki/File%3AB-2_Spirt_takes_off_and_lands_at_RAAF_Amberley%2C_Australia_during_BTF_mission_%288631704%29.jpg) by U.S. Air National Guard photo by Staff Sgt. Whitney Erhart, Public domain
26. **B-52**: [Bomber Task Force 24-4 refueling over Finland (3)](https://commons.wikimedia.org/wiki/File%3ABomber_Task_Force_24-4_refueling_over_Finland_%283%29.jpg) by Senior Airman Christopher Campbell, Public domain
27. **Tu-22M**: [Tupolev Tu-22M at Ramenskoye Airport 2012 (7727431148)](https://commons.wikimedia.org/wiki/File%3ATupolev_Tu-22M_at_Ramenskoye_Airport_2012_%287727431148%29.jpg) by Artem Katranzhi from Bakashikha, Russia, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
28. **Tu-95**: [Ту-95МС](https://commons.wikimedia.org/wiki/File%3A%D0%A2%D1%83-95%D0%9C%D0%A1.JPG) by Sergey Korovkin 84, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
29. **Tu-160**: [Ту-160 "Александр Голованов"](https://commons.wikimedia.org/wiki/File%3A%D0%A2%D1%83-160_%22%D0%90%D0%BB%D0%B5%D0%BA%D1%81%D0%B0%D0%BD%D0%B4%D1%80_%D0%93%D0%BE%D0%BB%D0%BE%D0%B2%D0%B0%D0%BD%D0%BE%D0%B2%22.JPG) by Sergey Korovkin 84, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
30. **C-130**: [C130 Hercules taxidriving on Autobahn DoD DF-ST-84-09439](https://commons.wikimedia.org/wiki/File%3AC130_Hercules_taxidriving_on_Autobahn_DoD_DF-ST-84-09439.jpg) by Senior Airman Glenda Pellum, Public domain
31. **C-17**: [USA - Air Force Boeing C-17A Globemaster III (3097787877)](https://commons.wikimedia.org/wiki/File%3AUSA_-_Air_Force_Boeing_C-17A_Globemaster_III_%283097787877%29.jpg) by Aleksandr Markin, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
32. **C-5**: [US AIR Force Stuttgart 02](https://commons.wikimedia.org/wiki/File%3AUS_AIR_Force_Stuttgart_02.jpg) by Ra Boe, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5)
33. **An-12**: [BL727 (14011663243)](https://commons.wikimedia.org/wiki/File%3ABL727_%2814011663243%29.jpg) by Alec Wilson from Hampton-in-Arden, UK, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
34. **An-26**: [An-26 14 red (11840854985)](https://commons.wikimedia.org/wiki/File%3AAn-26_14_red_%2811840854985%29.jpg) by Aleksandr Markin, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
35. **An-124**: [An-124 VDA](https://commons.wikimedia.org/wiki/File%3AAn-124_VDA.jpg) by Alexander Kopitar, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
36. **Il-76**: [Ilyushin Il-76 (7286107054)](https://commons.wikimedia.org/wiki/File%3AIlyushin_Il-76_%287286107054%29.jpg) by Aeroprints.com, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
37. **MQ-1**: [General Atomics MQ-1 Predator 163rd Reconnaissance Wing](https://commons.wikimedia.org/wiki/File%3AGeneral_Atomics_MQ-1_Predator_163rd_Reconnaissance_Wing.JPG) by United States Air Force, Public domain
38. **MQ-9**: [MQ9B - RIAT 2018 (28677100057)](https://commons.wikimedia.org/wiki/File%3AMQ9B_-_RIAT_2018_%2828677100057%29.jpg) by Airwolfhound from Hertfordshire, UK, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
39. **RQ-4**: [USAF RQ-4 in the rain at Anderson](https://commons.wikimedia.org/wiki/File%3AUSAF_RQ-4_in_the_rain_at_Anderson.jpg) by U.S. Air Force/Senior Airman Nichelle Anderson, Public domain
40. **AH-64**: [4-2 Soldiers conduct their call to fire training (6393614)](https://commons.wikimedia.org/wiki/File%3A4-2_Soldiers_conduct_their_call_to_fire_training_%286393614%29.jpg) by U.S. Army photo by Sgt. LaShic Patterson, Public domain
41. **AH-1**: [対戦車ヘリコプター (8465505054)](https://commons.wikimedia.org/wiki/File%3A%E5%AF%BE%E6%88%A6%E8%BB%8A%E3%83%98%E3%83%AA%E3%82%B3%E3%83%97%E3%82%BF%E3%83%BC_%288465505054%29.jpg) by JGSDF, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
42. **UH-60**: [10th CAB reconnaissance mission 131213-A-MH207-974](https://commons.wikimedia.org/wiki/File%3A10th_CAB_reconnaissance_mission_131213-A-MH207-974.jpg) by Capt. Peter Smedberg, Public domain
43. **CH-47**: [Boeing BV-414 CH-47F-BV Chinook (USA sn 11-08414, cn M.8414) (4-11-2024)](https://commons.wikimedia.org/wiki/File%3ABoeing_BV-414_CH-47F-BV_Chinook_%28USA_sn_11-08414%2C_cn_M.8414%29_%284-11-2024%29.jpg) by ZLEA, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
44. **NH90**: [NHIndustries NH 90 TTH 5D4 0662 (43791278461)](https://commons.wikimedia.org/wiki/File%3ANHIndustries_NH_90_TTH_5D4_0662_%2843791278461%29.jpg) by Ronnie Macdonald from Chelmsford and Largs, United Kingdom, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
45. **Tiger**: [Eurocopter EC665 Tigre (BHE) - Paris Air Show 2025](https://commons.wikimedia.org/wiki/File%3AEurocopter_EC665_Tigre_%28BHE%29_-_Paris_Air_Show_2025.jpg) by Kilyann Le Hen, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
46. **Mi-8/17**: [Mil Mi-8 HRZ](https://commons.wikimedia.org/wiki/File%3AMil_Mi-8_HRZ.jpg) by Suradnik13, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
47. **Mi-24**: [Mi-35 (Afghanistan Air Force)](https://commons.wikimedia.org/wiki/File%3AMi-35_%28Afghanistan_Air_Force%29.jpg) by Staff Sgt. Manuel J. Martinez, Public domain
48. **Mi-26**: [Russian Air Force, RF-95568, Mil Mi-26 Halo (51265590595)](https://commons.wikimedia.org/wiki/File%3ARussian_Air_Force%2C_RF-95568%2C_Mil_Mi-26_Halo_%2851265590595%29.jpg) by Anna Zvereva, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
49. **Mi-28**: [Iraqi Army Aviation Mi-28 front](https://commons.wikimedia.org/wiki/File%3AIraqi_Army_Aviation_Mi-28_front.jpg) by Capt. Timothy Irish, Public domain
50. **Ka-52**: [Ka-52 at an air show in Voronezh 2014](https://commons.wikimedia.org/wiki/File%3AKa-52_at_an_air_show_in_Voronezh_2014.jpg) by Роман Дергунов, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
51. **V-22**: [Iron Fist 25 - VMM-262 (Rein ) and JGSDF conduct Bilateral Insert (8888473)](https://commons.wikimedia.org/wiki/File%3AIron_Fist_25_-_VMM-262_%28Rein_%29_and_JGSDF_conduct_Bilateral_Insert_%288888473%29.jpg) by U.S. Marine Corps photo by Sgt. Tyler Andrews, Public domain
52. **Su-34**: [BomberExercise2018-03](https://commons.wikimedia.org/wiki/File%3ABomberExercise2018-03.jpg) by Ministry of Defence of the Russian Federation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
53. **Su-35**: [Sukhoi Su-35S at MAKS-2011 airshow](https://commons.wikimedia.org/wiki/File%3ASukhoi_Su-35S_at_MAKS-2011_airshow.jpg) by Alex Beltyukov, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
54. **Su-57**: [Су-57 строевой](https://commons.wikimedia.org/wiki/File%3A%D0%A1%D1%83-57_%D1%81%D1%82%D1%80%D0%BE%D0%B5%D0%B2%D0%BE%D0%B9.jpg) by Cebactoiiojlb, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
55. **J-20**: [J-20 fighter (44040541250)](https://commons.wikimedia.org/wiki/File%3AJ-20_fighter_%2844040541250%29.jpg) by emperornie, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
56. **Tejas**: [HAL Tejas1](https://commons.wikimedia.org/wiki/File%3AHAL_Tejas1.jpg) by Deb Rana, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
57. **Bayraktar TB2**: [Bayraktar TB2 of UAF, 2020, 09 (cropped)](https://commons.wikimedia.org/wiki/File%3ABayraktar_TB2_of_UAF%2C_2020%2C_09_%28cropped%29.jpg) by Ministry of Defence of Ukraine, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
58. **Shahed-136**: [2023 IRGC Aerospace Force achievements Exhibition in Kermanshah (018)](https://commons.wikimedia.org/wiki/File%3A2023_IRGC_Aerospace_Force_achievements_Exhibition_in_Kermanshah_%28018%29.jpg) by Behrouz Ahmadi / Fars Media Corporation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
59. **E-3**: [E-3C take off from R-W05R(3). (8751798333)](https://commons.wikimedia.org/wiki/File%3AE-3C_take_off_from_R-W05R%283%29._%288751798333%29.jpg) by Ken H / @chippyho, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)

</details>

## How well it works

Measured on 530 Commons photos that were held back from the references. Each held-back photo was taken by a
different photographer, or on a different day, from every reference photo of its type.

| | Right type first | Right type in the top five |
| --- | --- | --- |
| This tool | 66% | 88% |
| Type names only, no reference photos | 22% | 50% |

- When the close-call note was shown (34% of test photos), the first pick was wrong 57% of the time.
  Otherwise it was wrong 22% of the time.
- The most common mix-ups are between look-alikes, for example Mi-24 and Mi-28, Su-34 and Su-35, Su-27 and Su-35, and Rafale and Mirage 2000.
- Commons photos are mostly clear, well-framed shots by aviation photographers. Photos in the news are often harder
  (distance, haze, heavy crops, unusual angles, low resolution), so expect worse results on them.
- The tool can't tell when an aircraft is outside its list: in testing, photos of types it didn't know matched its
  reference photos as closely as photos of types it did.

## How it works

1. An image model, Google's [SigLIP base](https://huggingface.co/google/siglip-base-patch16-224) (Apache-2.0), turns
   the photo into a list of 768 numbers that describe what it looks like. The page runs the
   [ONNX version](https://huggingface.co/Xenova/siglip-base-patch16-224) (pinned revision) with
   [ONNX Runtime Web](https://onnxruntime.ai/). The model file is about 100 MB and is downloaded once.
2. The same was done in advance for 1,571 reference photos of the 59 types.
3. Each type's score is the average similarity of its 5 closest reference photos, plus a small weight (0.1) for
   the similarity to the type's name. Both were chosen on the reference photos alone, before the held-back photos
   were tested once.

No model was trained or fine-tuned. Adding a type means adding reference photos.

## Sources

- **Reference photos:** [Wikimedia Commons](https://commons.wikimedia.org/), only public domain, CC0, CC BY,
  CC BY-SA and Open Government Licence photos (508 public domain, 47 CC0, 295 CC BY, 697 CC BY-SA, 24 Open Government Licence). Each shown photo is credited under it on the page, and
  every reference photo is listed with its author, licence and page in [credits.json](credits.json). The page shows
  small, resized copies of the photos; the licences of the originals apply to them.
- **Recognition notes:** US Army Training Circular TC 3-01.80, *Visual Aircraft Recognition* (May 2017), approved for
  public release; distribution unlimited. The manual doesn't cover eight of the types (Su-34, Su-35, Su-57, J-20,
  Tejas, Bayraktar TB2, Shahed-136, E-3), so they have no notes. In the manual, the F-35's description repeats the
  F/A-18's word for word, and the J-10 and JF-17 share the same wings, fuselage and tail text, so the notes for those
  three types are not shown. Where the manual's country of origin is wrong or incomplete (it gives "Russia" for Soviet
  and Antonov designs and "France" for the NH90), the page shows a correction next to what the manual says.
- **Model:** SigLIP base patch16-224 by Google, Apache-2.0, via Xenova's ONNX conversion.

Public aircraft datasets on Hugging Face and elsewhere were checked first and not used. FGVC-Aircraft is for
non-commercial research only and mostly civil aircraft. The military aircraft sets give no source for their photos,
and a licence tag added by an uploader doesn't clear the photographers' rights. The satellite sets show aircraft
from above, not the views in news photos. Details: [build/DATASETS.md](build/DATASETS.md).

## Limits

- Only 59 types. Wing Loong II was planned but left out: its Wikimedia Commons category had only four photos.
  The Shahed-136 has only 13 usable photos, mostly of wreckage and displays, Results vary a lot by type:
  in testing, the Mi-24 and MiG-29 came first only 1 time in 9. Variants of a type are not told apart (for example, a Su-30 may come up as a Su-27).
- Markings, camouflage and operators are not used. A type's appearance can differ between countries and
  modifications, and the manual is from 2017.
- Photos of models, drawings, cockpits, close-ups and ground equipment were removed automatically, and 52 more
  (several types in one picture, people in the foreground, the wrong type) were removed by hand after checking.
  Some remaining reference photos still show other aircraft, for example Tu-95s with the fighters escorting them.
- The page needs a recent browser with WebAssembly. On a slow connection the first download takes a while.

## Run it yourself

It is a static page: open `index.html` through any local web server, for example `python3 -m http.server`, and visit
<http://localhost:8000>. `data.js` holds the reference numbers and display photos; the build scripts that made it are
in `build/`.

## Tests

```
node --test tests/
```

The tests check that the data tables agree, that every photo has an author and an allowed licence, that the scoring
returns every type once in order, and that the recorded accuracy figures are consistent.

## Licence

Code: MIT. Reference photos: their own licences, listed in [credits.json](credits.json). The SigLIP model: Apache-2.0.

Made by [OSINT JOURNO](https://github.com/OSINT-JOURNO).

## Related

- [photo-time-check](https://github.com/Ghongha007/photo-time-check): when could this photo have been taken? Metadata and shadows
- [id-decoder](https://github.com/Ghongha007/id-decoder): what a ship or aircraft identifier tells you
- [video-keyframes](https://github.com/Ghongha007/video-keyframes): sharp frames from each scene, for reverse image search
- [aitrace](https://github.com/Ghongha007/aitrace): check what an image or video file says about how it was made
