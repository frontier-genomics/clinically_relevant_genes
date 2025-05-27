import pandas as pd

def main():
    
    input_file = "./omim/omim_genemap2_march_2023.txt"
    output_file = "./omim/omim_genemap2_march_2023.csv"

    # Check if input file exists and has no comments
    # Comments can be stripped with:
    # grep -v ^# omim_genemap2_march_2023.txt > omim_genemap2_march_2023_tmp1.txt
    with open(input_file, "r") as f:
        for i, line in enumerate(f, 1):
            if line.lstrip().startswith("#"):
                raise Exception(f"Input file contains a comment line starting with '#' at line {i}")
    
    # Load OMIM genemap file and HGNC gene list
    genemap = pd.read_csv(input_file,
        sep="\t",
        names=[
            "chromosome", "genomic_position_start", "genomic_position_end",
            "cyto_location", "computed_cyto_location", "mim_number", "gene_symbols",
            "gene_name", "approved_gene_symbol", "entrez_gene_id", "ensembl_gene_id",
            "comments", "phenotypes", "mouse_gene_symbol_id"
        ],
        dtype=str
    )

    # Clean column names: convert to snake_case (similar to janitor::clean_names)
    genemap.columns = (
        genemap.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    # Add unique ID per row
    genemap["id"] = genemap.index + 1

    # Step 1: All entries
    print("All OMIM genes:", genemap["id"].nunique())  # 18161

    # Step 2: Keep rows with non-empty phenotype
    genemap1 = genemap[genemap["phenotypes"].fillna("") != ""]
    print("Genes with phenotype:", genemap1["id"].nunique())  # 6001

    # Step 3: Expand semicolon-separated phenotype list
    genemap2 = genemap1.assign(
        phenotype=genemap1["phenotypes"].str.split("; ")
    ).explode("phenotype")

    # Step 4: Exclude provisional phenotype entries (contains '?')
    genemap3 = genemap2[~genemap2["phenotype"].str.contains(r"\?", na=False)]
    print("Exclude provisional (?)-linked phenotypes:", genemap3["id"].nunique())  # 5552

    # Step 5: Exclude nondisease genes (phenotype contains [ or ])
    genemap4 = genemap3[~genemap3["phenotype"].str.contains(r"[\[\]]", na=False)]
    print("Exclude nondiseases ([]):", genemap4["id"].nunique())  # 5423

    # Step 6: Exclude susceptibility genes (phenotype contains { or })
    genemap5 = genemap4[~genemap4["phenotype"].str.contains(r"[{}]", na=False)]
    print("Exclude multifactorial disorders ({}):", genemap5["id"].nunique())  # 4774

    # Step 7: Keep genes with entrez or ensembl ID
    cols = [
        "id", "chromosome", "genomic_position_start", "genomic_position_end",
        "mim_number", "approved_gene_symbol", "entrez_gene_id", "ensembl_gene_id"
    ]
    genes_uniq = genemap5[cols].drop_duplicates()

    # Keep rows where either entrez_gene_id is not NaN or ensembl_gene_id is not empty
    genes_w_id = genes_uniq[
        genes_uniq["entrez_gene_id"].notna() | (genes_uniq["ensembl_gene_id"].fillna("") != "")
    ]
    print("Final gene list with IDs:", genes_w_id["id"].nunique())  # 4592

    final_list = genes_w_id.copy()

    print("Final unique IDs:", final_list["id"].nunique())  # 4592

    # Save to file
    output_columns = ["mim_number", "approved_gene_symbol", "entrez_gene_id", "ensembl_gene_id"]
    final_list[output_columns].to_csv(output_file, index=False)


if __name__ == "__main__":
    main()