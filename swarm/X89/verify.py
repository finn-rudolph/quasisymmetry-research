"""Run the characteristic-zero proof checks from the raw Bishop equations."""
import axis_layer
import branch_rank
import collision_certificate
import generators
import state_ranks


if __name__=="__main__":
    generators.main()
    state_ranks.main()
    for centre in ("u","v"):
        branch_rank.verify(centre)
    axis_layer.main()
    collision_certificate.main()
    print("All checks finished.",flush=True)
