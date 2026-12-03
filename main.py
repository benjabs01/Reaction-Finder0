from bakery import assert_equal
from dataclasses import dataclass
from drafter import *

set_website_title("Corgi Cafe")
set_site_information(
    author="Your Name",
    description="Order snacks for very good dogs.",
    sources="Thanks to the Drafter docs and my study group.",
    planning=["plan.pdf", "design.pdf"],
    links=["https://github.com/your-username/your-repository"]
)
hide_debug_information()
set_website_framed(False)

"""Dataclass to store reaction data"""
@dataclass
class Reaction:
    name: str
    reaction_type: str
    equation: str
    energy_change: float

"""State dataclass"""
@dataclass
class State:
    reaction_type: str
    target_product: str
    target_amount: float
    optimization: str
    selected_reaction: Reaction
    search_results: list[Reaction]
    reactant_masses: list[float]
    history: list[str]

"""Required data used to make searches for website functionality.
Can be expanded and altered."""
ALL_REACTIONS = [
    Reaction(
        "Methane Combustion",
        "Combustion",
        "CH4 + 2O2 -> CO2 + 2H2O",
        -890.7
    ),
    Reaction(
        "Propane Combustion",
        "Combustion",
        "C3H8 + 5O2 -> 3CO2 + 4H2O",
        -2220.0
    ),
    Reaction(
        "Ethane Combustion",
        "Combustion",
        "2C2H6 + 7O2 -> 4CO2 + 6H2O",
        -3121.4
    ),
    Reaction(
        "Butane Combustion",
        "Combustion",
        "2C4H10 + 13O2 -> 8CO2 + 10H2O",
        -5754.0
    ),
    Reaction(
        "Methanol Combustion",
        "Combustion",
        "2CH3OH + 3O2 -> 2CO2 + 4H2O",
        -1452.0
    ),
    Reaction(
        "Ethanol Combustion",
        "Combustion",
        "C2H5OH + 3O2 -> 2CO2 + 3H2O",
        -1366.3
    ),
    Reaction(
        "Acetylene Combustion",
        "Combustion",
        "2C2H2 + 5O2 -> 4CO2 + 2H2O",
        -2598.0
    ),
    Reaction(
        "HCl and NaOH",
        "Acid-Base",
        "HCl + NaOH -> NaCl + H2O",
        -57.3
    ),
    Reaction(
        "HCl and KOH",
        "Acid-Base",
        "HCl + KOH -> KCl + H2O",
        -57.3
    ),
    Reaction(
        "HBr and NaOH",
        "Acid-Base",
        "HBr + NaOH -> NaBr + H2O",
        -57.3
    ),
    Reaction(
        "HNO3 and NaOH",
        "Acid-Base",
        "HNO3 + NaOH -> NaNO3 + H2O",
        -57.3
    ),
    Reaction(
        "HNO3 and KOH",
        "Acid-Base",
        "HNO3 + KOH -> KNO3 + H2O",
        -57.3
    ),
    Reaction(
        "H2SO4 and NaOH",
        "Acid-Base",
        "H2SO4 + 2NaOH -> Na2SO4 + 2H2O",
        -114.6
    ),
    Reaction(
        "H2SO4 and KOH",
        "Acid-Base",
        "H2SO4 + 2KOH -> K2SO4 + 2H2O",
        -114.6
    ),
    Reaction(
        "Sodium and Chlorine",
        "Synthesis",
        "2Na + Cl2 -> 2NaCl",
        -822.0
    ),
    Reaction(
        "Hydrogen and Oxygen",
        "Synthesis",
        "2H2 + O2 -> 2H2O",
        -571.6
    ),
    Reaction(
        "Nitrogen and Hydrogen",
        "Synthesis",
        "N2 + 3H2 -> 2NH3",
        -92.2
    ),
    Reaction(
        "Calcium and Oxygen",
        "Synthesis",
        "2Ca + O2 -> 2CaO",
        -1270.2
    ),
    Reaction(
        "Magnesium and Oxygen",
        "Synthesis",
        "2Mg + O2 -> 2MgO",
        -1203.2
    ),
    Reaction(
        "Aluminum and Oxygen",
        "Synthesis",
        "4Al + 3O2 -> 2Al2O3",
        -1675.7
    ),
    Reaction(
        "Iron and Sulfur",
        "Synthesis",
        "Fe + S -> FeS",
        -100.4
    ),
    Reaction(
        "Hydrogen and Chlorine",
        "Synthesis",
        "H2 + Cl2 -> 2HCl",
        -184.6
    ),
]

"""Home drafter page"""
@route
def index(state: State) -> Page:
    """Creates 'home' page for website"""
    return Page(
        state,
        [
            Header("Reaction Finder"),
            Text("Find the most efficient reaction."),
            Text("Press start to begin"),
            Button("Start", "/search"),
        ],
    )

"""Search drafter page, Target product description should specify format"""
@route
def search(state: State) -> Page:
    """Display the reaction search form."""
    return Page(
        state,
        [
            Header("Find a Reaction"),
            "First, select the type of reaction you would like to search for./n
            Next enter the product you would like to produce by writing its chemical fomula,/n
            ex. Carbon Monoxide = CO/n
            Finally, enter the amount you would like to produce, as well as where you want an equation/n
            optimized for matter efficiency or energy efficiency."
            
            "Reaction Type:",
            SelectBox(
                "reaction_type",
                ["Combustion", "Acid-Base", "Synthesis"],
                state.reaction_type,
            ),

            "Target Product:",
            TextBox(
                "target_product",
                state.target_product,
            ),

            "Target Amount (g):",
            TextBox(
                "target_amount",
                state.target_amount,
                "number",
            ),

            "Optimization:",
            SelectBox(
                "optimization",
                ["Matter Efficiency", "Energy Efficiency"],
                state.optimization,
            ),

            Button("Find Reaction", "submit_search"),
            Button("View Search History", "history"),
        ],
    )


@route
def submit_search(state: State,
    reaction_type: str,
    target_product: str,
    target_amount: str,
    optimization: str
) -> Page:
    """Save the search information and show the results page."""
    
    state.reaction_type = reaction_type
    state.target_product = target_product
    state.target_amount = float(target_amount)
    state.optimization = optimization

    return results(state)


@route
def results(state: State) -> Page:
    """Display the current reaction search results."""

    state.search_results = filter_reactions(
        ALL_REACTIONS,
        state.reaction_type,
        state.target_product
    )

    if len(state.search_results) == 0:
        return Page(
            state,
            [
                Header("No Reaction Found"),
                Text(
                    "No reactions matched your reaction type "
                    "and target product."
                ),
                Button("Try Again", "new_search"),
            ],
        )

    state.selected_reaction = choose_best_reaction(
        state.search_results,
        state.target_product,
        state.optimization
    )

    result_text = format_reaction_result(
        state.selected_reaction,
        state.target_product,
        state.target_amount,
        state.optimization,
    )

    state.history.append(result_text)

    return Page(
        state,
        [
            Header("Search Results"),
            Text(result_text),
            Button("Open Calculator", "calculator"),
            Button("Find Another Reaction", "new_search"),
        ],
    )



@route
def calculator(state: State) -> Page:
    """Display the calculated reactant amounts."""

    state.reactant_masses = calculate_required_amount(
        state.selected_reaction,
        state.target_product,
        state.target_amount
    )

    list_reaction = split_equation(
        state.selected_reaction.equation
    )

    if len(state.reactant_masses) > 1:
        return Page(
            state,
            [
                Header("Reactant Calculator"),
                Text(
                    "Reaction: "
                    + state.selected_reaction.name
                ),
                Text(
                    "Target: "
                    + str(state.target_amount)
                    + " g "
                    + state.target_product
                ),
                Text("Required Reactants:"),
                Text(
                    str(round(state.reactant_masses[0], 2))
                    + " g of "
                    + list_reaction[1]
                ),
                Text(
                    str(round(state.reactant_masses[1], 2))
                    + " g of "
                    + list_reaction[3]
                ),
                Button("Back to Search", "new_search"),
            ],
        )

    return Page(
        state,
        [
            Header("Reactant Calculator"),
            Text(
                "Reaction: "
                + state.selected_reaction.name
            ),
            Text(
                "Target: "
                + str(state.target_amount)
                + " g "
                + state.target_product
            ),
            Text("Required Reactants:"),
            Text(
                str(round(state.reactant_masses[0], 2))
                + " g of "
                + list_reaction[1]
            ),
            Button("Back to Results", "results"),
        ],
    )


@route
def history(state: State) -> Page:
    """Display the user's previous reaction searches."""

    history_text = ""

    for search in state.history:
        history_text = history_text + search + "\n"

    if len(state.history) == 0:
        history_text = "You have no previous searches."

    return Page(
        state,
        [
            Header("Search History"),
            Text(history_text),
            Button("Clear History", "clear_history"),
            Button("Back to Search", "new_search"),
        ],
    )


@route
def clear_history(state: State) -> Page:
    """Clear all previous reaction searches."""

    state.history = []

    return history(state)


@route
def new_search(state: State) -> Page:
    """Start a new reaction search."""

    state.reaction_type = ""
    state.target_product = ""
    state.target_amount = 0
    state.optimization = "Matter Efficiency"
    state.selected_reaction = None
    state.search_results = []
    state.reactant_masses = []

    return search(state)


"""Helper functions below"""

def filter_reactions(reactions: list[Reaction],
    reaction_type: str,
    target_product: str) -> list[Reaction]:
    """Takes in the list of candidate reactions, user reaction type,
    user target prduct, and returns a filtered list of candidate
    reactions with only those values"""
    candidate_reactions = []
    for reaction in reactions:
        if reaction.reaction_type == reaction_type:
            products = ""
            taking = False
            for character in reaction.equation:
                if character == "-":
                    taking = True
                if taking:
                    products = products + character
            if target_product in products:
                candidate_reactions.append(reaction)
    return candidate_reactions


def calculate_matter_efficiency(reaction: Reaction,
    target_product: str) -> float:
    """Calculate the atom economy of a reaction by taking
    in a reaction, a target product and returning a float between 0-1."""
    list_equation = split_equation(reaction.equation)
    total_reactants_mass = 0.0
    target_product_mass = 0.0
    current_coefficient = 0
    reactant_taking = True

    for component in list_equation:
        if component == "->":
            reactant_taking = False

        elif component != "EMPTY":
            if str(component).isdigit():
                current_coefficient = int(component)

            elif reactant_taking:
                reactant_mass = calculate_molar_mass(component)
                total_reactants_mass = (total_reactants_mass +
                (reactant_mass * current_coefficient))

            elif component == target_product:
                product_mass = calculate_molar_mass(component)
                target_product_mass = (
                product_mass * current_coefficient)

    return target_product_mass / total_reactants_mass


def split_equation(reaction: str) -> list:
    """Processes a chemical equation and turns it into a list,
    seperating coefficients and molecular formulas"""
    split_equation_list = []
    products_reactants = reaction.split("->")
    reactants = products_reactants[0].split("+")
    products = products_reactants[1].split("+")
    reactant1 = reactants[0].strip()
    product1 = products[0].strip()
    
    if reactant1[0].isdigit():
        split_equation_list.append(int(reactant1[0]))
        split_equation_list.append(reactant1[1:])
    else:
        split_equation_list.append(1)
        split_equation_list.append(reactant1) 
    
    if len(reactants) > 1:
        reactant2 = reactants[1].strip()
        if reactant2[0].isdigit():
            split_equation_list.append(int(reactant2[0]))
            split_equation_list.append(reactant2[1:])
            split_equation_list.append("->")
        else:
            split_equation_list.append(1)
            split_equation_list.append(reactant2)
            split_equation_list.append("->")
    else:
        split_equation_list.append("EMPTY")
        split_equation_list.append("EMPTY")
        split_equation_list.append("->")
    
    
    if product1[0].isdigit():
        split_equation_list.append(int(product1[0]))
        split_equation_list.append(product1[1:])
    else:
        split_equation_list.append(1)
        split_equation_list.append(product1)
    
    if len(products) > 1:
        product2 = products[1].strip()
        if product2[0].isdigit():
            split_equation_list.append(int(product2[0]))
            split_equation_list.append(product2[1:])
        else:
            split_equation_list.append(1)
            split_equation_list.append(product2)
    else:
        split_equation_list.append("EMPTY")
        split_equation_list.append("EMPTY")

    return split_equation_list


def choose_best_reaction(search_results: list[Reaction],
    target_product: str,
    optimization: str) -> Reaction:
    """Uses a list of reactions, target product slected by the user,
    and the optimization chosen by the user to choose the best reaction,
    then returns the reaction"""
    best_reaction = search_results[0]
    if optimization == "Matter Efficiency":
        for reaction in search_results:
            efficiency = calculate_matter_efficiency(reaction, target_product)
            if efficiency > calculate_matter_efficiency(best_reaction, target_product):
                best_reaction = reaction
    elif optimization == "Energy Efficiency":
        for reaction in search_results:
            if reaction.energy_change < best_reaction.energy_change:
                best_reaction = reaction
    return best_reaction


def calculate_required_amount(reaction: Reaction,
    target_product: str,
    target_amount: float) -> list[float]:
    """Takes in a reaction, target product from the user and a target
    amount from the user and calculates the mass of each reactant needed,
    returning a list of floats."""

    required_reactant_masses = []
    list_reaction = split_equation(reaction.equation)

    product_coefficient = 1
    for index in range(len(list_reaction)):
        if list_reaction[index] == target_product:
            product_coefficient = list_reaction[index - 1]

    product_molar_mass = calculate_molar_mass(target_product)
    target_product_moles = target_amount / product_molar_mass

    reactants_list = []
    taking = True
    for component in list_reaction:
        if component == "->":
            taking = False
        elif taking and component != "EMPTY":
            reactants_list.append(component)

    reactant1_coefficient = reactants_list[0]
    reactant1_moles = target_product_moles * (
    reactant1_coefficient / product_coefficient)

    reactant_molar_mass1 = calculate_molar_mass(reactants_list[1])

    final_reactant1_mass = reactant1_moles * reactant_molar_mass1
    required_reactant_masses.append(final_reactant1_mass)

    if len(reactants_list) > 2:
        reactant2_coefficient = reactants_list[2]
        reactant2_moles = target_product_moles * (
        reactant2_coefficient / product_coefficient)

        reactant_molar_mass2 = calculate_molar_mass(reactants_list[3])

        final_reactant2_mass = reactant2_moles * reactant_molar_mass2
        required_reactant_masses.append(final_reactant2_mass)

    return required_reactant_masses
    

def format_reaction_result(
    reaction: Reaction,
    target_product: str,
    target_amount: float,
    optimization: str
) -> str:
    """Format the selected reaction information for display."""

    result = "Recommended Reaction: " + reaction.name + "\n"
    result = result + "Equation: " + reaction.equation + "\n"
    result = result + "Target: " + str(target_amount) + " g "
    result = result + target_product + "\n"
    result = result + "Optimization: " + optimization + "\n"
    result = result + "Energy Change: "
    result = result + str(reaction.energy_change) + " kJ/mol\n"

    return result

def calculate_molar_mass(formula: str) -> float:
    """Calculate the molar mass of a chemical formula."""

    element_masses = [
        ["H", 1.008],
        ["He", 4.003],
        ["Li", 6.94],
        ["Be", 9.012],
        ["B", 10.81],
        ["C", 12.011],
        ["N", 14.007],
        ["O", 15.999],
        ["F", 18.998],
        ["Ne", 20.180],
        ["Na", 22.990],
        ["Mg", 24.305],
        ["Al", 26.982],
        ["Si", 28.085],
        ["P", 30.974],
        ["S", 32.06],
        ["Cl", 35.45],
        ["Ar", 39.948],
        ["K", 39.098],
        ["Ca", 40.078],
        ["Sc", 44.956],
        ["Ti", 47.867],
        ["V", 50.942],
        ["Cr", 51.996],
        ["Mn", 54.938],
        ["Fe", 55.845],
        ["Co", 58.933],
        ["Ni", 58.693],
        ["Cu", 63.546],
        ["Zn", 65.38],
        ["Ga", 69.723],
        ["Ge", 72.630],
        ["As", 74.922],
        ["Se", 78.971],
        ["Br", 79.904],
        ["Kr", 83.798],
        ["Rb", 85.468],
        ["Sr", 87.62],
        ["Y", 88.906],
        ["Zr", 91.224],
        ["Nb", 92.906],
        ["Mo", 95.95],
        ["Tc", 98.0],
        ["Ru", 101.07],
        ["Rh", 102.906],
        ["Pd", 106.42],
        ["Ag", 107.868],
        ["Cd", 112.414],
        ["In", 114.818],
        ["Sn", 118.710],
        ["Sb", 121.760],
        ["Te", 127.60],
        ["I", 126.904],
        ["Xe", 131.293],
        ["Cs", 132.905],
        ["Ba", 137.327],
        ["La", 138.905],
        ["Ce", 140.116],
        ["Pr", 140.908],
        ["Nd", 144.242],
        ["Pm", 145.0],
        ["Sm", 150.36],
        ["Eu", 151.964],
        ["Gd", 157.25],
        ["Tb", 158.925],
        ["Dy", 162.500],
        ["Ho", 164.930],
        ["Er", 167.259],
        ["Tm", 168.934],
        ["Yb", 173.045],
        ["Lu", 174.967],
        ["Hf", 178.49],
        ["Ta", 180.948],
        ["W", 183.84],
        ["Re", 186.207],
        ["Os", 190.23],
        ["Ir", 192.217],
        ["Pt", 195.084],
        ["Au", 196.967],
        ["Hg", 200.592],
        ["Tl", 204.38],
        ["Pb", 207.2],
        ["Bi", 208.980],
        ["Po", 209.0],
        ["At", 210.0],
        ["Rn", 222.0],
        ["Fr", 223.0],
        ["Ra", 226.0],
        ["Ac", 227.0],
        ["Th", 232.038],
        ["Pa", 231.036],
        ["U", 238.029],
        ["Np", 237.0],
        ["Pu", 244.0],
        ["Am", 243.0],
        ["Cm", 247.0],
        ["Bk", 247.0],
        ["Cf", 251.0],
        ["Es", 252.0],
        ["Fm", 257.0],
        ["Md", 258.0],
        ["No", 259.0],
        ["Lr", 262.0],
        ["Rf", 267.0],
        ["Db", 268.0],
        ["Sg", 269.0],
        ["Bh", 270.0],
        ["Hs", 269.0],
        ["Mt", 278.0],
        ["Ds", 281.0],
        ["Rg", 282.0],
        ["Cn", 285.0],
        ["Nh", 286.0],
        ["Fl", 289.0],
        ["Mc", 290.0],
        ["Lv", 293.0],
        ["Ts", 294.0],
        ["Og", 294.0],
    ]

    total_mass = 0.0
    index = 0

    while index < len(formula):
        element = formula[index]
        index = index + 1

        if index < len(formula) and formula[index].islower():
            element = element + formula[index]
            index = index + 1

        number = ""

        while index < len(formula) and formula[index].isdigit():
            number = number + formula[index]
            index = index + 1

        if number == "":
            atom_count = 1
        else:
            atom_count = int(number)

        for item in element_masses:
            if item[0] == element:
                total_mass = total_mass + item[1] * atom_count

    return total_mass






"""Unit test below"""

"""Helper functions"""

#Filter Reactions
assert_equal(
    filter_reactions(ALL_REACTIONS, "Combustion", "CO2"),
    ALL_REACTIONS[0:7]
)

assert_equal(
    filter_reactions(ALL_REACTIONS, "Acid-Base", "NaCl"),
    [ALL_REACTIONS[7]]
)

assert_equal(
    filter_reactions(ALL_REACTIONS, "Synthesis", "CO2"),
    []
)

# Split Equation
assert_equal(
    split_equation("CH4 + 2O2 -> CO2 + 2H2O"),
    [1, "CH4", 2, "O2", "->", 1, "CO2", 2, "H2O"]
)

assert_equal(
    split_equation("HCl + NaOH -> NaCl + H2O"),
    [1, "HCl", 1, "NaOH", "->", 1, "NaCl", 1, "H2O"]
)

assert_equal(
    split_equation("2H2 + O2 -> 2H2O"),
    [2, "H2", 1, "O2", "->", 2, "H2O", "EMPTY", "EMPTY"]
)

# Calculate Matter Efficiency
assert_equal(
    round(
        calculate_matter_efficiency(ALL_REACTIONS[0], "CO2"),
        3
    ),
    0.550
)

assert_equal(
    round(
        calculate_matter_efficiency(ALL_REACTIONS[0], "H2O"),
        3
    ),
    0.450
)

assert_equal(
    round(
        calculate_matter_efficiency(ALL_REACTIONS[7], "NaCl"),
        3
    ),
    0.764
)

# Choose Best Reaction
assert_equal(
    choose_best_reaction(
        [ALL_REACTIONS[0], ALL_REACTIONS[1]],
        "CO2",
        "Matter Efficiency"
    ),
    ALL_REACTIONS[1]
)

assert_equal(
    choose_best_reaction(
        [ALL_REACTIONS[0], ALL_REACTIONS[1]],
        "CO2",
        "Energy Efficiency"
    ),
    ALL_REACTIONS[1]
)

assert_equal(
    choose_best_reaction(
        [ALL_REACTIONS[7], ALL_REACTIONS[14]],
        "NaCl",
        "Energy Efficiency"
    ),
    ALL_REACTIONS[14]
)

# Calculate Required Amount
assert_equal(
    [
        round(value, 2)
        for value in calculate_required_amount(
            ALL_REACTIONS[0], "CO2", 10
        )
    ],
    [3.65, 14.54]
)

assert_equal(
    [
        round(value, 2)
        for value in calculate_required_amount(
            ALL_REACTIONS[7], "NaCl", 10
        )
    ],
    [6.24, 6.84]
)

assert_equal(
    [
        round(value, 2)
        for value in calculate_required_amount(
            ALL_REACTIONS[1], "CO2", 20
        )
    ],
    [6.68, 24.24]
)

# Calculate Molar Mass
assert_equal(
    round(calculate_molar_mass("O2"), 3),
    31.998
)

assert_equal(
    round(calculate_molar_mass("H2O"), 3),
    18.015
)

assert_equal(
    round(calculate_molar_mass("NaCl"), 3),
    58.44
)

# Format Reaction Result
assert_equal(
    format_reaction_result(
        ALL_REACTIONS[0],
        "CO2",
        10.0,
        "Matter Efficiency"
    ),
    "Recommended Reaction: Methane Combustion\n"
    "Equation: CH4 + 2O2 -> CO2 + 2H2O\n"
    "Target: 10.0 g CO2\n"
    "Optimization: Matter Efficiency\n"
    "Energy Change: -890.7 kJ/mol\n"
)


"""Route unit tests"""

# 1. index route
assert_equal(
    index(
        State("", "", 0, "Matter Efficiency", None, [], [], [])
    ),
    Page(
        State("", "", 0, "Matter Efficiency", None, [], [], []),
        [
            Header("Reaction Finder"),
            Text("Find the most efficient reaction."),
            Text("Press start to begin"),
            Button("Start", "/search"),
        ],
    )
)

# 2. search route
assert_equal(
    search(
        State("", "", 0, "Matter Efficiency", None, [], [], [])
    ),
    Page(
        State("", "", 0, "Matter Efficiency", None, [], [], []),
        [
            Header("Find a Reaction"),
            "Reaction Type:",
            SelectBox(
                "reaction_type",
                ["Combustion", "Acid-Base", "Synthesis"],
                "",
            ),
            "Target Product:",
            TextBox("target_product", ""),
            "Target Amount:",
            TextBox("target_amount", 0, "number"),
            "Optimization:",
            SelectBox(
                "optimization",
                ["Matter Efficiency", "Energy Efficiency"],
                "Matter Efficiency",
            ),
            Button("Find Reaction", "submit_search"),
            Button("View Search History", "history"),
        ],
    )
)

# 3. submit_search & 4. results routes
assert_equal(
    submit_search(
        State("", "", 0, "Matter Efficiency", None, [], [], []),
        "Acid-Base",
        "NaCl",
        "10",
        "Matter Efficiency",
    ),
    Page(
        State(
            "Acid-Base",
            "NaCl",
            10.0,
            "Matter Efficiency",
            ALL_REACTIONS[7],
            [ALL_REACTIONS[7]],
            [],
            [
                "Recommended Reaction: HCl and NaOH\n"
                "Equation: HCl + NaOH -> NaCl + H2O\n"
                "Target: 10.0 g NaCl\n"
                "Optimization: Matter Efficiency\n"
                "Energy Change: -57.3 kJ/mol\n"
            ],
        ),
        [
            Header("Search Results"),
            Text(
                "Recommended Reaction: HCl and NaOH\n"
                "Equation: HCl + NaOH -> NaCl + H2O\n"
                "Target: 10.0 g NaCl\n"
                "Optimization: Matter Efficiency\n"
                "Energy Change: -57.3 kJ/mol\n"
            ),
            Button("Open Calculator", "calculator"),
            Button("Find Another Reaction", "new_search"),
        ],
    )
)

# results route (no match edge case)
assert_equal(
    results(
        State(
            "Synthesis",
            "CO2",
            10.0,
            "Matter Efficiency",
            None,
            [],
            [],
            [],
        )
    ),
    Page(
        State(
            "Synthesis",
            "CO2",
            10.0,
            "Matter Efficiency",
            None,
            [],
            [],
            [],
        ),
        [
            Header("No Reaction Found"),
            Text(
                "No reactions matched your reaction type "
                "and target product."
            ),
            Button("Try Again", "new_search"),
        ],
    )
)

# 5. calculator route
expected_masses = calculate_required_amount(
    ALL_REACTIONS[7], "NaCl", 10.0
)

assert_equal(
    calculator(
        State(
            "Acid-Base",
            "NaCl",
            10.0,
            "Matter Efficiency",
            ALL_REACTIONS[7],
            [ALL_REACTIONS[7]],
            [],
            [],
        )
    ),
    Page(
        State(
            "Acid-Base",
            "NaCl",
            10.0,
            "Matter Efficiency",
            ALL_REACTIONS[7],
            [ALL_REACTIONS[7]],
            expected_masses,
            [],
        ),
        [
            Header("Reactant Calculator"),
            Text("Reaction: HCl and NaOH"),
            Text("Target: 10.0 g NaCl"),
            Text("Required Reactants:"),
            Text("6.24 g of HCl"),
            Text("6.84 g of NaOH"),
            Button("Back to Search", "new_search"),
        ],
    )
)

# 6. history route
assert_equal(
    history(
        State("", "", 0, "Matter Efficiency", None, [], [], [])
    ),
    Page(
        State("", "", 0, "Matter Efficiency", None, [], [], []),
        [
            Header("Search History"),
            Text("You have no previous searches."),
            Button("Clear History", "clear_history"),
            Button("Back to Search", "new_search"),
        ],
    )
)

# 7. clear_history route
assert_equal(
    clear_history(
        State(
            "",
            "",
            0,
            "Matter Efficiency",
            None,
            [],
            [],
            ["Previous search entry"],
        )
    ),
    Page(
        State("", "", 0, "Matter Efficiency", None, [], [], []),
        [
            Header("Search History"),
            Text("You have no previous searches."),
            Button("Clear History", "clear_history"),
            Button("Back to Search", "new_search"),
        ],
    )
)

# 8. new_search route
assert_equal(
    new_search(
        State(
            "Combustion",
            "CO2",
            25.0,
            "Energy Efficiency",
            ALL_REACTIONS[0],
            [ALL_REACTIONS[0]],
            [9.12, 36.35],
            ["Entry 1"],
        )
    ),
    Page(
        State(
            "",
            "",
            0,
            "Matter Efficiency",
            None,
            [],
            [],
            ["Entry 1"],
        ),
        [
            Header("Find a Reaction"),
            "Reaction Type:",
            SelectBox(
                "reaction_type",
                ["Combustion", "Acid-Base", "Synthesis"],
                "",
            ),
            "Target Product:",
            TextBox("target_product", ""),
            "Target Amount:",
            TextBox("target_amount", 0, "number"),
            "Optimization:",
            SelectBox(
                "optimization",
                ["Matter Efficiency", "Energy Efficiency"],
                "Matter Efficiency",
            ),
            Button("Find Reaction", "submit_search"),
            Button("View Search History", "history"),
        ],
    )
)

"""Start Server"""
start_server(
    State(
        "",
        "",
        0,
        "Matter Efficiency",
        None,
        [],
        [],
        []
    )
)
