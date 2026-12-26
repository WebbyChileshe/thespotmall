// Every category and item on the site. Edit this file to add items or change prices.
// The menu and the category pages are built from it.
// shape: "tall" or "wide" suits the picture; leave it out for squarer products.
const CATALOG = [
  { slug: "furniture", name: "Furniture", image: "sofa", items: [
    { id: "recliner-sofa", name: "Recliner Sofa Set", detail: "Reclining seats with a chaise", price: "K16,800", image: "sofa", shape: "wide" },
    { id: "double-bed", name: "Double Bed Set", detail: "Base, mattress and headboard", price: "K4,990", image: "bed" },
    { id: "casablanca", name: "Casablanca TV Stand", detail: "Available in three finishes", price: "K2,160", image: "tv-stand", shape: "wide" },
    { id: "marrakesh", name: "Marrakesh TV Stand", detail: "200cm wide, in three finishes", price: "K3,380", image: "marrakesh", shape: "wide" },
    { id: "outdoor-set", name: "Outdoor Set", detail: "Round table with four folding chairs", price: "K3,499", image: "outdoor" },
  ] },
  { slug: "refrigerators", name: "Refrigerators", image: "fridge", items: [
    { id: "h225tts", name: "Hisense H225TTS", detail: "161L top freezer, titan silver", price: "K5,670", image: "h225tts", shape: "tall" },
    { id: "h310bit", name: "Hisense H310BIT", detail: "224L bottom freezer, metallic inox", price: "K7,350", image: "h310bit", shape: "tall" },
    { id: "h370bit", name: "Hisense H370BIT", detail: "265L bottom freezer, inox", price: "K8,160", image: "h370bit", shape: "tall" },
    { id: "h370bit-wd", name: "Hisense H370BIT-WD", detail: "265L with water dispenser, metallic inox", price: "K8,290", image: "h370bit-wd", shape: "tall" },
    { id: "h370bmib-wd", name: "Hisense H370BMIB-WD", detail: "269L with water dispenser, black mirror", price: "K9,240", image: "h370bmib-wd", shape: "tall" },
    { id: "h450bit-wd", name: "Hisense H450BIT-WD", detail: "347L with water dispenser, titanium inox", price: "K8,870", image: "h450bit-wd", shape: "tall" },
    { id: "h450bmib-wd", name: "Hisense H450BMIB-WD", detail: "347L with water dispenser, mirror", price: "K9,950", image: "h450bmib-wd", shape: "tall" },
  ] },
  { slug: "smart-tvs", name: "Smart TVs", image: "tv", items: [] },
  { slug: "air-conditioners", name: "Air Conditioners", image: "aircon", items: [
    { id: "sharp-9000", name: "Sharp Inverter 9000 BTU", detail: "Split unit", price: "K8,890", image: "sharp-aircon", shape: "wide" },
    { id: "sharp-12000", name: "Sharp Inverter 12000 BTU", detail: "Split unit", price: "K9,570", image: "sharp-aircon", shape: "wide" },
    { id: "sharp-18000", name: "Sharp Inverter 18000 BTU", detail: "Split unit", price: "K14,080", image: "sharp-aircon", shape: "wide" },
    { id: "sharp-24000", name: "Sharp Inverter 24000 BTU", detail: "Split unit", price: "K16,090", image: "sharp-aircon", shape: "wide" },
  ] },
  { slug: "washing-machines", name: "Washing Machines", image: "washer", items: [] },
  { slug: "cookers", name: "Cookers & Ovens", image: "oven", items: [
    { id: "dss556", name: "Defy Cooker DSS556", detail: "Four plates with oven", price: "K7,150", image: "dss556", shape: "tall" },
    { id: "dss694", name: "Defy Cooker DSS694", detail: "Four plates with oven", price: "K7,550", image: "cooker", shape: "tall" },
  ] },
  { slug: "small-appliances", name: "Small Appliances", image: "mzbl1a", items: [
    { id: "mzaf03", name: "Marzotti Air Fryer", detail: "Model MZAF03", price: "K1,999", image: "air-fryer" },
    { id: "mzbl1a", name: "Marzotti 2 in 1 Glass Jug Blender", detail: "Model MZBL1A", price: "K970", image: "mzbl1a" },
    { id: "mzbl1b", name: "Marzotti Blender", detail: "Model MZBL1B", price: "K850", image: "mzbl1b" },
    { id: "mzbl1c", name: "Marzotti 2 in 1 Blender", detail: "Model MZBL1C", price: "K590", image: "mzbl1c" },
    { id: "mzsg1d", name: "Marzotti Waffle Maker", detail: "Model MZSG1D", price: "K450", image: "mzsg1d" },
    { id: "mzsg2d", name: "Marzotti Sandwich Maker", detail: "Model MZSG2D", price: "K550", image: "mzsg2d" },
    { id: "mzsg3d", name: "Marzotti Sandwich Maker", detail: "Model MZSG3D", price: "K550", image: "mzsg3d" },
  ] },
  { slug: "solar", name: "Solar & Backup", image: "solar", items: [] },
  { slug: "commercial", name: "Commercial Equipment", image: "slushy", items: [
    { id: "slushy", name: "Slushy Machine", detail: "Three tanks for cold drinks", price: "K34,650", image: "slushy" },
  ] },
];
