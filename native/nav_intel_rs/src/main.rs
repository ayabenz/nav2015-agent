use std::{env, fs, path::PathBuf, process::ExitCode};

fn main() -> ExitCode {
    let args: Vec<String> = env::args().collect();
    if args.len() != 5 || args[1] != "catalog" || args[3] != "--output" {
        eprintln!("Usage: nav-intel-rs catalog SOURCE_TXT_DIR_OR_ZIP --output CATALOG_JSON");
        return ExitCode::from(2);
    }
    let source = PathBuf::from(&args[2]);
    let output = PathBuf::from(&args[4]);
    match nav_intel_rs::catalog_path(&source) {
        Ok(inventory) => {
            let content = match serde_json::to_vec(&inventory) {
                Ok(data) => data,
                Err(error) => { eprintln!("Serialization error: {error}"); return ExitCode::FAILURE; }
            };
            if let Some(parent) = output.parent() {
                if let Err(error) = fs::create_dir_all(parent) {
                    eprintln!("Cannot create output directory: {error}");
                    return ExitCode::FAILURE;
                }
            }
            if let Err(error) = fs::write(&output, content) {
                eprintln!("Cannot write {}: {error}", output.display());
                return ExitCode::FAILURE;
            }
            eprintln!("Rust source catalog: {} objects, types={:?}", inventory.objects.len(), nav_intel_rs::summarize(&inventory));
            ExitCode::SUCCESS
        }
        Err(error) => { eprintln!("Source catalog failed: {error}"); ExitCode::FAILURE }
    }
}
