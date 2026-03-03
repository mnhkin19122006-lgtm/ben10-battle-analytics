def clean_data(aliens, battles):
   
    aliens.columns = (
        aliens.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    battles.columns = (
        battles.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    
    aliens = aliens.drop_duplicates()
    battles = battles.drop_duplicates()

    aliens = aliens.reset_index(drop=True)
    battles = battles.reset_index(drop=True)

    return aliens, battles