"""Study content. In every question the FIRST option is the correct one;
the app shuffles the options before showing them."""

FORMULAS = {
    "Area and perimeter": [
        ("Rectangle area", r"A = l \times w"),
        ("Rectangle perimeter", r"P = 2l + 2w"),
        ("Triangle area", r"A = \frac{1}{2}bh"),
        ("Circle area", r"A = \pi r^2"),
        ("Circle circumference", r"C = 2\pi r"),
        ("Trapezoid area", r"A = \frac{1}{2}(b_1 + b_2)h"),
    ],
    "Volume": [
        ("Rectangular prism", r"V = l \times w \times h"),
        ("Cylinder", r"V = \pi r^2 h"),
        ("Cone", r"V = \frac{1}{3}\pi r^2 h"),
        ("Sphere", r"V = \frac{4}{3}\pi r^3"),
    ],
    "Algebra": [
        ("Slope", r"m = \frac{y_2 - y_1}{x_2 - x_1}"),
        ("Slope-intercept form", r"y = mx + b"),
        ("Quadratic formula", r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}"),
        ("Distance between points", r"d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}"),
        ("Difference of squares", r"a^2 - b^2 = (a + b)(a - b)"),
    ],
    "Triangles and trigonometry": [
        ("Pythagorean theorem", r"a^2 + b^2 = c^2"),
        ("Sine", r"\sin\theta = \frac{\text{opposite}}{\text{hypotenuse}}"),
        ("Cosine", r"\cos\theta = \frac{\text{adjacent}}{\text{hypotenuse}}"),
        ("Tangent", r"\tan\theta = \frac{\text{opposite}}{\text{adjacent}}"),
    ],
    "Percents, averages and interest": [
        ("Percent", r"\% = \frac{\text{part}}{\text{whole}} \times 100"),
        ("Mean (average)", r"\bar{x} = \frac{\text{sum of values}}{\text{number of values}}"),
        ("Simple interest", r"I = Prt"),
        ("Compound interest", r"A = P\left(1 + \frac{r}{n}\right)^{nt}"),
    ],
}

SCIENCE = {
    1: [
        ("Which sense do you use to hear music?", ["Hearing", "Taste", "Smell", "Sight"]),
        ("What do plants need to grow?", ["Water and sunlight", "Candy and milk", "Toys", "Darkness only"]),
        ("Which of these is a living thing?", ["A dog", "A rock", "A chair", "A spoon"]),
        ("What do we see in the sky that gives us light during the day?", ["The Sun", "A lamp", "A cloud", "A kite"]),
        ("Which season is usually the coldest?", ["Winter", "Summer", "Spring", "Fall"]),
    ],
    2: [
        ("What is water called when it is frozen solid?", ["Ice", "Steam", "Fog", "Rain"]),
        ("Which part of a plant takes in water from the soil?", ["Roots", "Flower", "Fruit", "Petals"]),
        ("What does a caterpillar turn into?", ["A butterfly or moth", "A spider", "A bee", "A worm"]),
        ("Which object will a magnet pull?", ["An iron nail", "A wooden stick", "A plastic cup", "A paper bag"]),
        ("Where do most cactus plants live?", ["Deserts", "Oceans", "Frozen ice caps", "Deep caves"]),
    ],
    3: [
        ("What are the three common states of matter?", ["Solid, liquid, gas", "Hot, warm, cold", "Big, medium, small", "Rock, sand, soil"]),
        ("What force pulls objects toward Earth?", ["Gravity", "Magnetism", "Friction", "Electricity"]),
        ("What tool measures temperature?", ["Thermometer", "Ruler", "Balance scale", "Stopwatch"]),
        ("An animal that eats only plants is called a...", ["Herbivore", "Carnivore", "Omnivore", "Predator"]),
        ("What do we call the remains or traces of living things from long ago?", ["Fossils", "Crystals", "Magnets", "Minerals"]),
    ],
    4: [
        ("What causes day and night?", ["Earth spinning on its axis", "Earth orbiting the Sun", "The Moon blocking the Sun", "Clouds moving"]),
        ("Which material conducts electricity best?", ["Copper", "Rubber", "Wood", "Glass"]),
        ("What is the slow wearing away and moving of rock and soil called?", ["Erosion", "Evaporation", "Condensation", "Digestion"]),
        ("What type of energy does a moving car have?", ["Kinetic energy", "Sound energy only", "Nuclear energy", "No energy"]),
        ("In a food chain, a green plant is a...", ["Producer", "Consumer", "Decomposer", "Predator"]),
    ],
    5: [
        ("What process do plants use to make food from sunlight?", ["Photosynthesis", "Digestion", "Erosion", "Condensation"]),
        ("Which planet is the largest in our solar system?", ["Jupiter", "Earth", "Mars", "Saturn"]),
        ("Water vapor turning into liquid water is called...", ["Condensation", "Evaporation", "Melting", "Freezing"]),
        ("Which of these is a mixture?", ["Salad", "Pure gold", "Oxygen gas", "Distilled water"]),
        ("What gas makes up most of Earth's atmosphere?", ["Nitrogen", "Oxygen", "Carbon dioxide", "Hydrogen"]),
    ],
    6: [
        ("What is the basic unit of life?", ["The cell", "The atom", "The organ", "The tissue"]),
        ("Which layer of Earth do we live on?", ["Crust", "Mantle", "Outer core", "Inner core"]),
        ("What causes the seasons on Earth?", ["The tilt of Earth's axis", "Earth's distance from the Moon", "Ocean currents", "Sunspots"]),
        ("Heat moving through direct contact is called...", ["Conduction", "Convection", "Radiation", "Reflection"]),
        ("What tool measures air pressure?", ["Barometer", "Thermometer", "Anemometer", "Rain gauge"]),
    ],
    7: [
        ("Which organelle releases most of a cell's usable energy?", ["Mitochondrion", "Nucleus", "Cell wall", "Vacuole"]),
        ("What body system carries oxygen around in the blood?", ["Circulatory system", "Digestive system", "Skeletal system", "Nervous system"]),
        ("Which cell part is found in plant cells but not animal cells?", ["Cell wall", "Nucleus", "Cell membrane", "Cytoplasm"]),
        ("What molecule carries genetic information?", ["DNA", "Glucose", "Water", "Salt"]),
        ("Two species that both benefit from living together show...", ["Mutualism", "Parasitism", "Predation", "Competition"]),
    ],
    8: [
        ("Which particle has a negative charge?", ["Electron", "Proton", "Neutron", "Nucleus"]),
        ("What is the chemical symbol for sodium?", ["Na", "So", "S", "Sd"]),
        ("Newton's first law is also called the law of...", ["Inertia", "Gravity", "Energy", "Momentum change"]),
        ("A car travels 150 km in 3 hours. What is its average speed?", ["50 km/h", "45 km/h", "153 km/h", "450 km/h"]),
        ("What is a substance with a pH of 3?", ["An acid", "A base", "Neutral", "A metal"]),
    ],
    9: [
        ("Cell division that makes two identical body cells is called...", ["Mitosis", "Meiosis", "Osmosis", "Fertilization"]),
        ("Water moving across a membrane toward higher solute concentration is...", ["Osmosis", "Active transport", "Respiration", "Translation"]),
        ("If both parents are Bb, what chance does a child have of being bb?", ["25%", "50%", "75%", "0%"]),
        ("Which molecules speed up chemical reactions in living things?", ["Enzymes", "Lipids", "Nucleotides", "Sugars"]),
        ("In DNA, adenine pairs with...", ["Thymine", "Guanine", "Cytosine", "Uracil"]),
    ],
    10: [
        ("What does an element's atomic number tell you?", ["Number of protons", "Number of neutrons", "Total mass", "Number of bonds"]),
        ("What type of bond shares electrons between atoms?", ["Covalent", "Ionic", "Metallic", "Hydrogen"]),
        ("About how many particles are in one mole?", ["6.02 × 10²³", "3.14 × 10²³", "9.81 × 10²", "1.60 × 10⁻¹⁹"]),
        ("Balance: __H₂ + O₂ → 2H₂O. What goes in the blank?", ["2", "1", "3", "4"]),
        ("Which group contains the least reactive elements?", ["Noble gases", "Halogens", "Alkali metals", "Alkaline earth metals"]),
    ],
    11: [
        ("What net force gives a 4 kg object an acceleration of 3 m/s²?", ["12 N", "7 N", "1.33 N", "0.75 N"]),
        ("What is the unit of electrical resistance?", ["Ohm", "Volt", "Ampere", "Watt"]),
        ("A 2 kg object moves at 3 m/s. What is its kinetic energy?", ["9 J", "6 J", "18 J", "12 J"]),
        ("If a wave's speed stays the same and its frequency doubles, its wavelength...", ["Halves", "Doubles", "Stays the same", "Quadruples"]),
        ("A 12 V battery is connected to a 4 Ω resistor. What is the current?", ["3 A", "48 A", "8 A", "0.33 A"]),
    ],
    12: [
        ("What does the second law of thermodynamics say about an isolated system?", ["Its entropy never decreases", "Its energy always increases", "Its temperature is always zero", "Its mass always doubles"]),
        ("What happens to an equilibrium when more reactant is added?", ["It shifts toward products", "It shifts toward reactants", "Nothing changes", "The reaction stops"]),
        ("What is the pH of a 0.01 M HCl solution at 25 °C?", ["2", "1", "12", "0.01"]),
        ("Where does the Krebs cycle take place in eukaryotic cells?", ["Mitochondrial matrix", "Nucleus", "Ribosome", "Golgi apparatus"]),
        ("After two half-lives, how much of a radioactive sample remains?", ["25%", "50%", "12.5%", "0%"]),
    ],
}

HISTORY = {
    "Leaders": [
        ("I was the first president of the United States and led the Continental Army.", ["George Washington", "Thomas Jefferson", "Benjamin Franklin", "John Adams"]),
        ("I was U.S. president during the Civil War and issued the Emancipation Proclamation.", ["Abraham Lincoln", "Ulysses S. Grant", "Andrew Jackson", "Theodore Roosevelt"]),
        ("I spent 27 years in prison and became South Africa's first Black president.", ["Nelson Mandela", "Desmond Tutu", "Kwame Nkrumah", "Kofi Annan"]),
        ("I was Britain's prime minister for most of World War II.", ["Winston Churchill", "Neville Chamberlain", "Clement Attlee", "Tony Blair"]),
        ("I was the last active ruler of ancient Egypt's Ptolemaic dynasty.", ["Cleopatra VII", "Nefertiti", "Hatshepsut", "Ramses II"]),
    ],
    "Rights and freedom": [
        ("I gave the \"I Have a Dream\" speech in Washington, D.C., in 1963.", ["Martin Luther King Jr.", "Malcolm X", "John Lewis", "Frederick Douglass"]),
        ("I refused to give up my bus seat in Montgomery, Alabama, in 1955.", ["Rosa Parks", "Harriet Tubman", "Ruby Bridges", "Coretta Scott King"]),
        ("I escaped slavery, then guided others to freedom on the Underground Railroad.", ["Harriet Tubman", "Sojourner Truth", "Rosa Parks", "Ida B. Wells"]),
        ("I led India's nonviolent independence movement, including the 1930 Salt March.", ["Mahatma Gandhi", "Jawaharlal Nehru", "Subhas Chandra Bose", "B. R. Ambedkar"]),
        ("I was arrested for voting in the 1872 U.S. presidential election.", ["Susan B. Anthony", "Elizabeth Cady Stanton", "Clara Barton", "Jane Addams"]),
    ],
    "Scientists and inventors": [
        ("I won Nobel Prizes in both physics and chemistry for my work on radioactivity and new elements.", ["Marie Curie", "Rosalind Franklin", "Lise Meitner", "Ada Lovelace"]),
        ("I developed the theory of relativity, including E = mc².", ["Albert Einstein", "Isaac Newton", "Niels Bohr", "Galileo Galilei"]),
        ("I described the laws of motion and universal gravitation in a 1687 book.", ["Isaac Newton", "Johannes Kepler", "Albert Einstein", "Nicolaus Copernicus"]),
        ("I wrote a famous algorithm for Charles Babbage's Analytical Engine in the 1840s.", ["Ada Lovelace", "Grace Hopper", "Marie Curie", "Katherine Johnson"]),
        ("I was a NASA mathematician who checked the orbit calculations for John Glenn's 1962 flight.", ["Katherine Johnson", "Sally Ride", "Mae Jemison", "Grace Hopper"]),
    ],
    "Explorers and artists": [
        ("I was the first person to walk on the Moon.", ["Neil Armstrong", "Buzz Aldrin", "Yuri Gagarin", "John Glenn"]),
        ("I painted the Mona Lisa and sketched flying machines.", ["Leonardo da Vinci", "Michelangelo", "Raphael", "Vincent van Gogh"]),
        ("I was the first woman to fly solo across the Atlantic Ocean.", ["Amelia Earhart", "Bessie Coleman", "Sally Ride", "Harriet Quimby"]),
        ("I was a Shoshone woman who helped the Lewis and Clark expedition.", ["Sacagawea", "Pocahontas", "Wilma Mankiller", "Maria Tallchief"]),
        ("I was a Mexican painter famous for my self-portraits.", ["Frida Kahlo", "Georgia O'Keeffe", "Mary Cassatt", "Diego Rivera"]),
    ],
}
